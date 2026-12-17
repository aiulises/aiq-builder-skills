# AIQ Agent Bootstrap v1 — Context Routing Contract

Status: PROPOSED / draft, not installed in agent runtimes. This contract extends existing playbooks/github-agent-workflow.md and the frozen 15-skill portfolio. Product repo instructions always win.

## Startup, every task
1. Identify repo, environment, user intent, read/write level, task risk. Unknown => stop and ask one specific question.
2. Read only target repo entry point (AGENTS.md, CLAUDE.md) and mandatory product constitution. For MrAI read STATUS.md then CONTROL_LAYER, APPROVAL_MATRIX, BUSINESS_MODE; for HairPlan read CLAUDE.md, ARCHITECTURE_RULES and CONSTITUTION as relevant.
3. Inspect git status, branch, diff and affected code. Read no more than 1 matching skill and 1 matching playbook initially. Escalate to additional files only on an explicit dependency.
4. Retrieve authoritative state from its owner: operational MrAI STATUS, product code/architecture from product repo, PM NEXT/BLOCKED/DONE from aiq-agent-system, reusable lessons from aiq-builder-skills. Never treat chat memory as live truth.
5. Produce short task packet: task, scope, source of truth, expected output, acceptance tests, risk, GO boundary. One agent writes; second reviews.
6. Follow canonical Golden Path: discover → verify → plan → build on owned branch → test → prove → owner GO for red zones/deploy → observe → learn.

## Routing matrix
| Intent | Mandatory project files | Skill/playbook selection | Gate |
|---|---|---|---|
| HairPlan UI | HairPlan CLAUDE.md + ARCHITECTURE_RULES; touched UI | web-product-quality or premium-product-gate | mobile/browser button truth |
| HairPlan salon inventory/mix | HairPlan architecture + affected domain/routes/db | universal-event-contract if events affected | tenant isolation, stock journal, tests |
| Lead Radar booking | Lead Radar branch AGENTS/CLAUDE + provider contract + active runtime | web-product-quality or universal-event-contract | evidence-based booking vendor detection |
| MrAI automation | MrAI STATUS, CONTROL_LAYER, APPROVAL_MATRIX, BUSINESS_MODE | existing cost/health/restore guards | owner-approved bounded autonomy |
| Auth / RLS / secrets | Target product rules + MrAI approvals | universal-secret-scan (MrAI owned) | RED ZONE; no unattended change |
| Hetzner / backup | MrAI approvals + verified runtime manifests | restore/storage/deployment-provenance guard | restore proof and GO |
| Pricing / subscriptions | Product rules + server entitlements contract | aiq-server-entitlements, pricing-offer-arch | backend entitlement negative tests |
| Shopify | Shopify target repo rules and theme instructions | commerce-payments if checkout affected | duplicate live theme; preview and owner GO |
| General discovery | Repo entry + actual code | none until justified | read-only |

## Context efficiency
- L0 typo: entry + touched file only.
- L1 component: entry + imports + test.
- L2 feature: entry + architecture + 1 skill + feature tests.
- L3 system: add ADR, contracts, integration proof.
- L4 security/incident: full affected trust boundary and independent reviewer.
Budgets in Golden Path are soft planning targets, not API-enforced quotas. No bulk ingestion of Drive, chat transcripts, or every skill.

## Skill and memory promotion
- A discovered issue is a task/incident, NOT automatically a new skill.
- Fix + reproducible regression + review => propose a lesson in an existing skill or playbook.
- Record source commit and observed tests; keep project status in owner repo, not global memory.
- Do not create Skill #16, auto-install external repositories, or sync private chat/PII/secrets.
- External skills: source provenance, pinned version, static scan (e.g. NVIDIA SkillSpector), manual review, sandbox trial, owner GO, then install in approved runtime. Scanner pass alone does not mean trusted.

## Readiness checks
1. Task router chooses the correct repo/mandatory files for each of 8 fixtures.
2. Wrong repo, missing entry, conflicting branches, missing mandatory rules => fail closed.
3. No secret values, no production write, no unapproved download.
4. One task packet per task, handoff under context budget, one writer per worktree.
5. Confirm agent-specific boot hooks for Claude Code, Codex, Antigravity, Grokbot; until verified mark UNKNOWN.
6. Record which file version/SHA was actually read. Do not claim read because link exists.

## Rollout
R0 documentation (this draft) → R1 deterministic local read-only router with fixture tests → R2 repo-specific entrypoint wiring in draft PRs → R3 real agent smoke tests → R4 approval-gated rollout. Never merge or deploy automatically.


## R1.1 — Indexed context routing lab (2026-12-18)
This extends the existing prototype in place. It is not a new runtime, model router, skill, installed hook or permission authority. The old CLI without a manifest remains compatible for existing fixtures; it is a legacy advisory locator, not verified repository identity. Use the opt-in indexed mode for reviewed worktree navigation.

```bash
python3 scripts/aiq_context_router.py --repo /path/to/checkout --product example --task ui --manifest /approved/private/navigation-overlay.json
python3 -m unittest discover -s tests -p 'test_aiq*router.py' -v
```

The overlay is independently reviewed against the canonical source registry and exact Git revisions, kept private for private repositories. Minimal schema:

```json
{"schema_version":1,"products":{"example":{"repo":"example/sample","source_sha":"<reviewed 40-character commit SHA>","entry":["AGENTS.md"],"tasks":{"ui":{"risk":"NORMAL_REVIEW","files":["src/ui.ts","tests/ui.test.ts"]}}}}}
```

The script performs local Git metadata checks, confirms origin identity without exposing the remote URL, requires the pinned SHA, refuses stale or modified route files, checks tracked paths and applicable ancestor AGENTS/CLAUDE instructions, refuses traversal, symlinks, sensitive paths, unknown tasks and over-budget routes. It returns an advisory packet of mandatory entry files and task-specific files, never opens product file contents or runs any command suggested by a document. No network, external dependency, model call, vector DB, workflow or deployment. Local Git metadata is not a trust or authorization boundary; the current product rules, actual review and owner GO still apply. The private overlay is routing metadata, never a new source of business or security truth. Refresh only through reviewed diffs; until then mismatched revisions fail closed. No auto-refresh or scan-all fallback.

Progressive disclosure: read mandatory rules → exact candidate files → relevant imports/tests only on evidence → broader audit when required. For complex/system/strict tasks, split and expand deliberately; the file cap must not suppress mandatory legal, safety or architecture context. Risk labels are conservative hints, never authorization. If no route matches, select an explicit product/task and manually use the Golden Path. A read-only adapter for each client may later invoke the same script; no startup hooks installed here.

Measured in offline synthetic tests: 26 tests (6 preexisting, 20 new) pass, plus 20 private path-routing cases using synthetic Git checkouts of matching file counts. Candidate count compared with full Git tree is a search-space proxy, not measured token/time reduction versus real agent workflow. Next benchmark: fixed 20 paired tasks, same product revision/model/settings, manual existing flow vs indexed flow; record time to correct source, files actually opened, tool calls, input tokens, total cost, correct file recall, wrong-repo access, acceptance-test correctness. Target 10× less irrelevant search/context only if correctness, security and scope do not regress. Do not promise 10× end-to-end speed. Stop adoption if any critical route misses required files, any guard fails, or manual flow is faster.

Task Bus / loops / CI / Docker remain untouched. Compare existing contracts and concurrency guarantees offline before any adapter; no new bus, job engine, queue broker, scheduler or Docker service. Record task identifiers, source refs, permission, deadline, budget, cancellation, idempotency, evidence and reviewer in the existing task-envelope proposal, not a second schema without review. Agent learning promotes only reproduced, reviewed lessons into existing memory. No autonomous loop or model training.
