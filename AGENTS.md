# AIQ Product Engineering System

Read the relevant `skills/*/SKILL.md`, `project-skills/*/SKILL.md` and playbook for the requested task. The target product repository's current rules and the user's instructions take precedence.

Audit before building. Identify canonical checkout, branch, status, diff, architecture, owner and data source. Classify existing pieces as ALREADY EXISTS / PARTIAL / MISSING / LEGACY / DO NOT REBUILD. Reuse and connect first.

Keep one authoritative source per fact. Separate AI inference from persisted truth, test output from deployment, and deployment from user-visible proof. Preserve user edits and use isolated worktrees for simultaneous writers.

Do not commit, push, deploy, publish, send customer messages, spend money or change external automation without explicit authority for that action. Report the exact proof and remaining gap.

For UI/UX, content, screen layout, responsiveness and interaction reviews, read [`playbooks/aiq-premium-experience-standard.md`](playbooks/aiq-premium-experience-standard.md). It is a support playbook, not a new canonical skill. Inventory gaps first; follow the target product's design system and security gates.

For every AI-enabled feature, AI infrastructure task, security-sensitive change or continuity review, read [`playbooks/GLOBAL_AI_INFRASTRUCTURE_PLAYBOOK.md`](playbooks/GLOBAL_AI_INFRASTRUCTURE_PLAYBOOK.md). Design a provider-neutral, Guardian-gated, Plan A/B/C and AI OFF; separate local-only from local-preferred; fail closed before any unapproved egress. This is a global engineering requirement, not authority to change runtime, install models, buy hardware, or deploy. Existing product rules and founder approval remain binding. All agents use the shared entry protocol in [the Golden Path](playbooks/github-agent-workflow.md); record which rules and revision were actually loaded, not just that a file exists.
