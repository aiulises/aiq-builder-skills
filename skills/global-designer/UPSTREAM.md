# Global Designer · Upstream reference inventory
**Date:** 2026-12-14. This is a source lock and review record, not an installer or runtime dependency lock. The copies in `references/` are provided for directed reading within the AIQ support skill, and no external executable code or hooks are included. All commit identifiers below were verified through the GitHub API at discovery. A new upstream revision requires review; no automatic updates.

| Source | Pinned commit | Scope/status |
| --- | --- | --- |
| [Emil Kowalski skills](https://github.com/emilkowalski/skills/tree/8660acef2380863cd8a6f40febd208e4f396d0d2) | `8660acef2380863cd8a6f40febd208e4f396d0d2` | REPO-RESIDENT: seven selected text-only skill directories, including their companion Markdown files, MIT LICENSE copied unchanged. Not an auto-install into other applications. |
| [Anthropic skills — frontend-design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | REPO-RESIDENT: frontend-design SKILL.md and its Apache-2.0 LICENSE.txt copied unchanged. No other skills imported. |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/a328db604d6a90b52baf19e1a9258dd468e479c1) | `a328db604d6a90b52baf19e1a9258dd468e479c1` | REVIEW REQUIRED: repository reports Apache-2.0. Full skill includes scripts/agent configuration/assets; no execution or import. |
| [Liquid Glass Lab](https://github.com/TheTechBot/liquid-glass-lab/tree/8be7f7437d8efa52dd9b331003230971064f6692) | `8be7f7437d8efa52dd9b331003230971064f6692` | REVIEW REQUIRED: repository reports MIT; skill directory includes runnable renderer/native/web assets. Not installed. |
| [The Best Liquid Glass](https://github.com/lzq20121022-tech/the-best-liquid-glass/tree/6ee84fc6a8c502cb475faae43d58e42e089738d5) | `6ee84fc6a8c502cb475faae43d58e42e089738d5` | REVIEW REQUIRED: repository reports MIT; skill bundles executable JS, HTML and media. Not installed. |
| [Vercel agent skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97) | `18e8440f8e9eebe072fe1617bf19af957e942a97` | REVIEW REQUIRED: web-design-guidelines and react-best-practices candidate paths; redistribution license not established in source inventory. Not vendored. |
| [Remotion skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a) | `5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a` | REVIEW REQUIRED: remotion-best-practices and related composition/render docs. Redistribution and commercial/runtime license not established; no code/runtime imported. |

## What this bundle actually installs
An AIQ support skill and local readable copies of selected upstream **documentation**. These files have matching upstream text and preserved license files, were checked for text-only packaging, and screened for common installation, credential, remote-execution and destructive-command patterns; the review is not a comprehensive security audit and code snippets are not executed. No package manager, app plugin, paid API, Blender addon, external MCP, remote script or third-party runtime is installed by this commit. Do not assume this registers skills on a user's MacBook or in another coding agent. Do not treat authors' performance claims or reference-video counts as verified product results.

## Controlled adoption
1. Decide the user job and choose the narrowest existing skill; verify exact upstream license (including bundled media) and inspect every proposed package file, executable, outbound capability and supply-chain revision before use.
2. Prefer the existing product engine and first-party assets. If a new dependency or skill installation is truly needed, propose exact pinned scope, cost, permissions, rollback and isolated functional/performance test, then obtain the required approval. Never install all variants indiscriminately, enable new agent permissions or run arbitrary scripts.
3. Credentials, customer data, partner records, private assets and real login forms are out of scope of third-party experiments. Keep user/tenant context separate. Document actual tool access and results; no automatic merge, deployment or spend.

License notices:
- [Emil Kowalski MIT](references/emil-kowalski/LICENSE)
- [Anthropic frontend-design Apache 2.0](references/anthropics/skills/frontend-design/LICENSE.txt)
