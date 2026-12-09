# AIQ Product Engineering System

Read the relevant `skills/*/SKILL.md`, `project-skills/*/SKILL.md` and playbook for the requested task. The target product repository's current rules and the user's instructions take precedence.

Audit before building. Identify canonical checkout, branch, status, diff, architecture, owner and data source. Classify existing pieces as ALREADY EXISTS / PARTIAL / MISSING / LEGACY / DO NOT REBUILD. Reuse and connect first.

Keep one authoritative source per fact. Separate AI inference from persisted truth, test output from deployment, and deployment from user-visible proof. Preserve user edits and use isolated worktrees for simultaneous writers.

Do not commit, push, deploy, publish, send customer messages, spend money or change external automation without explicit authority for that action. Report the exact proof and remaining gap.

For UI/UX, content, screen layout, responsiveness and interaction reviews, read [`playbooks/aiq-premium-experience-standard.md`](playbooks/aiq-premium-experience-standard.md). It is a support playbook, not a new canonical skill. Inventory gaps first; follow the target product's design system and security gates.

For every frontend/UX task, follow the Founder intent → delivered experience protocol in section 7 of the premium experience playbook. Use a product requirement/coverage ledger, map informal founder language to existing area/child controls, and reconcile actual code plus rendered evidence against every requirement before reporting completion. Documentation, coding, tests, visual approval and deployment are distinct milestones; UNKNOWN is not PASS. This applies to every agent/model using this repository.

Treat founder screenshots and recordings as first-class input. Follow section 8 of the premium experience playbook: evidence ID, intent, concrete observations, component mapping, sanitized evidence reference, actual before/after and motion proof. Never assume another client has attachment access or publish sensitive screenshots.
