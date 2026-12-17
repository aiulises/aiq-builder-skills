#!/usr/bin/env python3
"""AIQ read-only context router. Stdlib only. Never reads secret files or fetches network."""
import argparse
import json
import pathlib
import sys
import os
import re
import subprocess
from urllib.parse import urlsplit

ROUTES = {
    "hairplan": {
        "markers": ("HairPlanPro",),
        "entry": ("CLAUDE.md", "docs/ARCHITECTURE_RULES.md", "docs/CONSTITUTION.md"),
        "skills": {"ui": "aiq-web-product-quality", "inventory": "aiq-universal-event-contract",
                   "auth": "aiq-universal-secret-scan"},
    },
    "lead-radar": {
        "markers": ("lead-radar",),
        "entry": ("AGENTS.md", "CLAUDE.md"),
        "skills": {"ui": "aiq-web-product-quality", "booking": "aiq-universal-event-contract",
                   "auth": "aiq-universal-secret-scan"},
    },
    "mrai": {
        "markers": ("MrAI-Private-Brain",),
        "entry": ("STATUS.md", "docs/CONTROL_LAYER.md", "docs/APPROVAL_MATRIX.md", "docs/BUSINESS_MODE.md"),
        "skills": {"backup": "restore-guard", "security": "aiq-universal-secret-scan",
                   "automation": "cost-guardian"},
    },
}
RISK = {"auth", "security", "backup", "infra", "payments", "database"}
ALIASES = {"hairplanpro": "hairplan", "mr.ai": "mrai", "mrai-private-brain": "mrai"}

def route(root, product, task):
    product = ALIASES.get(product.lower(), product.lower())
    if product not in ROUTES:
        raise ValueError("Unknown product; explicit product required")
    cfg = ROUTES[product]
    root = pathlib.Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("Repository directory missing")
    if root.name.lower() not in tuple(x.lower() for x in cfg["markers"]):
        raise ValueError("Directory name does not match requested product")
    present = [p for p in cfg["entry"] if (root / p).is_file()]
    if product == "lead-radar":
        if not present:
            raise ValueError("Lead Radar agent entry missing on this branch")
    elif len(present) != len(cfg["entry"]):
        raise ValueError("Mandatory product entry file missing; stop before work")
    task = task.lower()
    matched = [key for key in cfg["skills"] if key in task]
    if len(matched) > 1:
        raise ValueError("Ambiguous task; select one primary skill")
    return {"status": "ROUTED_NOT_EXECUTED", "product": product,
            "root": str(root), "read_first": present,
            "suggested_skill": cfg["skills"][matched[0]] if matched else None,
            "risk_gate": "OWNER_GO_REQUIRED" if any(x in task for x in RISK) else "NORMAL_REVIEW",
            "next": "Read listed files, verify git state and product contracts; no automatic download or modification"}

# Indexed mode extends the draft's original router without changing its callers.
# The manifest is a private, reviewed navigation overlay, not authorization.
SAFE_EXTENSIONS = {".md", ".py", ".ts", ".tsx", ".js", ".mjs", ".json", ".yaml", ".yml", ".sql"}
BLOCKED_PARTS = {"secrets", "credentials", "logs", "runtime", ".runtime", "node_modules", ".git", "backups"}
MAX_FILES = 12
MAX_MANIFEST_BYTES = 128 * 1024


def git_read(root, *args):
    """Read local Git metadata only; no fetch, checkout, hooks, or remote connection."""
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    # Do not let inherited repository/index overrides redirect the inspection.
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE"):
        env.pop(key, None)
    try:
        proc = subprocess.run(["git", "-C", str(root), *args], env=env,
                              capture_output=True, check=True, timeout=5)
        return proc.stdout.decode("utf-8", errors="strict").strip("\n")
    except (OSError, subprocess.SubprocessError, UnicodeError) as exc:
        raise ValueError("Local Git metadata unavailable; stop before work") from exc


def origin_identity(origin):
    """Return repository identity only; never emit the raw remote (may contain credentials)."""
    if origin.startswith("git@github.com:"):
        value = origin.removeprefix("git@github.com:")
    else:
        u = urlsplit(origin)
        if u.scheme not in {"https", "ssh"} or u.hostname != "github.com":
            raise ValueError("Unsupported Git remote; verify repository manually")
        value = u.path.removeprefix("/")
    value = value.removesuffix(".git")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value):
        raise ValueError("Unrecognized Git repository identity")
    return value.lower()


def valid_path(value):
    if not isinstance(value, str) or not value or "\\" in value or any(ord(c) < 32 for c in value):
        raise ValueError("Invalid manifest path")
    path = pathlib.PurePosixPath(value)
    if path.is_absolute() or str(path) != value or ".." in path.parts or (path.suffix.lower() not in SAFE_EXTENSIONS and path.name != "Dockerfile"):
        raise ValueError("Non-portable or unsupported manifest path")
    if any(p.lower() in BLOCKED_PARTS or p.lower().startswith((".env", "id_rsa", "id_ed25519"))
           for p in path.parts):
        raise ValueError("Sensitive path not permitted in navigation overlay")
    return value


def load_manifest(path):
    try:
        with pathlib.Path(path).open("rb") as f:
            raw = f.read(MAX_MANIFEST_BYTES + 1)
        if len(raw) > MAX_MANIFEST_BYTES:
            raise ValueError("Manifest exceeds size budget")
        data = json.loads(raw)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("Manifest unavailable or invalid") from exc
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("products"), dict):
        raise ValueError("Unsupported manifest schema")
    return data


def indexed_route(root, product, task, manifest):
    """Return a bounded task packet; no file content or customer data is read."""
    root = pathlib.Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("Repository directory missing")
    product, task = product.lower(), task.lower()
    products = manifest.get("products") if isinstance(manifest, dict) and manifest.get("schema_version") == 1 else None
    if not isinstance(products, dict) or product not in products:
        raise ValueError("Unknown indexed product; explicit product required")
    cfg = products[product]
    if not isinstance(cfg, dict) or not isinstance(cfg.get("tasks"), dict) or task not in cfg["tasks"]:
        raise ValueError("Unknown or ambiguous task; choose one explicit task key")
    spec = cfg["tasks"][task]
    if not isinstance(spec, dict) or spec.get("risk") not in {"NORMAL_REVIEW", "OWNER_GO_REQUIRED"}:
        raise ValueError("Missing or invalid risk gate")
    if spec["risk"] == "NORMAL_REVIEW" and any(term in task for term in RISK | {"rls", "privacy", "routing", "deploy", "queue", "fallback", "ai", "sharing", "image", "automation"}):
        raise ValueError("Sensitive task cannot be marked normal")
    if pathlib.Path(git_read(root, "rev-parse", "--show-toplevel")).resolve() != root:
        raise ValueError("Select the repository root, not a nested folder")
    identity = origin_identity(git_read(root, "config", "--get", "remote.origin.url"))
    if identity != str(cfg.get("repo", "")).lower():
        raise ValueError("Repository identity mismatch")
    head = git_read(root, "rev-parse", "HEAD")
    expected = cfg.get("source_sha")
    if not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{40}", expected):
        raise ValueError("Missing reviewed source SHA")
    # A new revision needs explicit manifest refresh/review; never treat old
    # paths as current authority even when they happen to continue to exist.
    if expected != head:
        raise ValueError("Manifest revision differs from checkout; refresh and review before routing")
    entry, files = cfg.get("entry"), spec.get("files")
    if not isinstance(entry, list) or "AGENTS.md" not in entry or not isinstance(files, list) or not files:
        raise ValueError("Mandatory entry and task files required")
    combined = list(dict.fromkeys(valid_path(p) for p in entry + files))
    # Read Git tree metadata at exact HEAD, not candidate file contents.
    tracked = set(git_read(root, "ls-tree", "-r", "--name-only", "-z", "HEAD").split("\0")) - {""}
    # An index must not hide more specific agent instructions. Include any
    # tracked ancestor rules; stop on untracked rules instead of ignoring them.
    entry = list(dict.fromkeys(entry))
    ancestors = {pathlib.PurePosixPath(".")}
    for path in combined:
        ancestors.update(pathlib.PurePosixPath(path).parents)
    for folder in sorted(ancestors, key=lambda x: (len(x.parts), str(x))):
        for name in ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md"):
            path = str(folder / name)
            if path in tracked and path not in entry:
                entry.append(path)
            elif path not in tracked and ((root / path).exists() or (root / path).is_symlink()):
                raise ValueError("Untracked applicable agent rules; review before routing")
    combined = list(dict.fromkeys(entry + combined))
    if len(combined) > MAX_FILES:
        raise ValueError("Task exceeds file budget; split task or request expanded scope")
    for path in combined:
        f = root / path
        if path not in tracked or not f.is_file() or f.resolve() != f:
            raise ValueError("Missing, untracked or symlinked route file; review index")
    if git_read(root, "status", "--porcelain", "--untracked-files=no", "--", *combined):
        raise ValueError("Selected route files changed in worktree; review diff before routing")
    return {"status": "ROUTED_NOT_EXECUTED", "product": product, "repo": identity,
            "source_sha": head, "task": task, "read_first": entry,
            "read_next": [p for p in combined if p not in entry],
            "risk_gate": spec["risk"], "candidate_files": len(combined),
            "tracked_file_count": len(tracked), "file_budget": MAX_FILES,
            "next": "Read mandatory rules first, verify task contract and approval; expand only on evidence.",
            "authorization": "NONE_GRANTED", "content_read": False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", required=True, help="Existing local checkout path")
    p.add_argument("--product", required=True)
    p.add_argument("--manifest", help="Reviewed private navigation overlay (indexed mode)")
    p.add_argument("--task", required=True, help="Task class, e.g. ui, inventory, booking, auth, backup")
    a = p.parse_args()
    try:
        result = indexed_route(a.repo, a.product, a.task, load_manifest(a.manifest)) if a.manifest else route(a.repo, a.product, a.task)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except ValueError as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())

