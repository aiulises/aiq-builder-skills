"""Offline indexed router tests. No network, runtime or production data."""
import copy
import importlib.util
import pathlib
import subprocess
import tempfile
import unittest

MODULE = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "aiq_context_router.py"
spec = importlib.util.spec_from_file_location("aiq_context_router", MODULE)
router = importlib.util.module_from_spec(spec)
spec.loader.exec_module(router)


class IndexedTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name) / "arbitrary-worktree"
        self.root.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Synthetic")
        self.git("remote", "add", "origin", "https://github.com/example/sample.git")
        for path in ["AGENTS.md", "docs/rules.md", "src/ui.ts", "src/auth.ts", "tests/ui.test.ts"]:
            f = self.root / path
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("synthetic\n")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.manifest = {"schema_version": 1, "products": {"sample": {
            "repo": "example/sample", "source_sha": self.git("rev-parse", "HEAD"),
            "entry": ["AGENTS.md", "docs/rules.md"], "tasks": {
                "ui": {"risk": "NORMAL_REVIEW", "files": ["src/ui.ts", "tests/ui.test.ts"]},
                "auth": {"risk": "OWNER_GO_REQUIRED", "files": ["src/auth.ts"]}
            }}}}

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def run_route(self, task="ui"):
        return router.indexed_route(self.root, "sample", task, self.manifest)

    def test_exact_route_and_no_execution(self):
        r = self.run_route()
        self.assertEqual(r["read_first"], ["AGENTS.md", "docs/rules.md"])
        self.assertEqual(r["read_next"], ["src/ui.ts", "tests/ui.test.ts"])
        self.assertEqual(r["authorization"], "NONE_GRANTED")
        self.assertFalse(r["content_read"])
        self.assertEqual(r["candidate_files"], 4)

    def test_owner_gate(self):
        self.assertEqual(self.run_route("auth")["risk_gate"], "OWNER_GO_REQUIRED")

    def test_unknown_task(self):
        with self.assertRaises(ValueError): self.run_route("ui auth")

    def test_unknown_product(self):
        with self.assertRaises(ValueError): router.indexed_route(self.root, "other", "ui", self.manifest)

    def test_wrong_remote(self):
        self.git("remote", "set-url", "origin", "https://github.com/example/other.git")
        with self.assertRaises(ValueError): self.run_route()

    def test_stale_manifest(self):
        self.manifest["products"]["sample"]["source_sha"] = "0" * 40
        with self.assertRaises(ValueError): self.run_route()

    def test_dirty_route(self):
        (self.root / "src/ui.ts").write_text("changed")
        with self.assertRaises(ValueError): self.run_route()

    def test_deleted_entry(self):
        (self.root / "AGENTS.md").unlink()
        with self.assertRaises(ValueError): self.run_route()

    def test_no_traversal(self):
        self.manifest["products"]["sample"]["tasks"]["ui"]["files"] = ["../outside.md"]
        with self.assertRaises(ValueError): self.run_route()

    def test_secret_denial(self):
        self.manifest["products"]["sample"]["tasks"]["ui"]["files"] = ["secrets/config.json"]
        with self.assertRaises(ValueError): self.run_route()

    def test_untracked_denial(self):
        (self.root / "src/other.ts").write_text("not tracked")
        self.manifest["products"]["sample"]["tasks"]["ui"]["files"] = ["src/other.ts"]
        with self.assertRaises(ValueError): self.run_route()

    def test_symlink_denial(self):
        (self.root / "src/ui.ts").unlink()
        (self.root / "src/ui.ts").symlink_to(self.root / "src/auth.ts")
        with self.assertRaises(ValueError): self.run_route()

    def test_over_budget(self):
        self.manifest["products"]["sample"]["tasks"]["ui"]["files"] = [f"src/{i}.ts" for i in range(13)]
        with self.assertRaises(ValueError): self.run_route()

    def test_risk_cannot_downgrade(self):
        self.manifest["products"]["sample"]["tasks"]["auth"]["risk"] = "NORMAL_REVIEW"
        with self.assertRaises(ValueError): self.run_route("auth")

    def test_remote_credentials_never_returned(self):
        self.git("remote", "set-url", "origin", "https://fake-token@github.com/example/sample.git")
        self.assertNotIn("fake-token", str(self.run_route()))

    def test_nested_root_denial(self):
        with self.assertRaises(ValueError):
            router.indexed_route(self.root / "src", "sample", "ui", self.manifest)

    def test_dockerfile_explicitly_supported(self):
        self.assertEqual(router.valid_path("Dockerfile"), "Dockerfile")

    def test_untracked_nested_agent_rules_block(self):
        (self.root / "src/AGENTS.md").write_text("unreviewed")
        with self.assertRaises(ValueError): self.run_route()

    def test_tracked_nested_agent_rules_included(self):
        (self.root / "src/AGENTS.md").write_text("synthetic rule")
        self.git("add", "src/AGENTS.md")
        self.git("commit", "-qm", "nested rule")
        self.manifest["products"]["sample"]["source_sha"] = self.git("rev-parse", "HEAD")
        self.assertIn("src/AGENTS.md", self.run_route()["read_first"])

    def test_bad_manifest_schema(self):
        with self.assertRaises(ValueError):
            router.indexed_route(self.root, "sample", "ui", {"schema_version": 2})


if __name__ == "__main__":
    unittest.main()
