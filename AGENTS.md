# AIQ Product Engineering System

Read the relevant `skills/*/SKILL.md`, `project-skills/*/SKILL.md` and playbook for the requested task. The target product repository's current rules and the user's instructions take precedence.

Audit before building. Identify canonical checkout, branch, status, diff, architecture, owner and data source. Classify existing pieces as ALREADY EXISTS / PARTIAL / MISSING / LEGACY / DO NOT REBUILD. Reuse and connect first.

Keep one authoritative source per fact. Separate AI inference from persisted truth, test output from deployment, and deployment from user-visible proof. Preserve user edits and use isolated worktrees for simultaneous writers.

Do not commit, push, deploy, publish, send customer messages, spend money or change external automation without explicit authority for that action. Report the exact proof and remaining gap.

For UI/UX, content, screen layout, responsiveness and interaction reviews, read [`playbooks/aiq-premium-experience-standard.md`](playbooks/aiq-premium-experience-standard.md). It is a support playbook, not a new canonical skill. Inventory gaps first; follow the target product's design system and security gates.

## HairPlan ecosystem — human-first product DNA
For strategy, research, design or implementation involving Lead Radar, HairPlan.PRO, HairPlan Me, HairPass or the shared intelligence layer, read [`docs/AIQ_HAIRPLAN_LIVING_INTELLIGENCE_GLOBAL_VISION.md`](docs/AIQ_HAIRPLAN_LIVING_INTELLIGENCE_GLOBAL_VISION.md), especially sections 7–8. Automate work around the relationship, not the relationship itself; use the founder’s experience and evidence from real users to validate the three ordered value gates. The vision is guidance, not a new canonical skill or authorization for feature work, external actions, merge or deploy.

## Mandatory founder design gate — all builders
Before any user-facing design or implementation, read `skills/premium-product-gate/SKILL.md` and `playbooks/aiq-premium-experience-standard.md`. This applies to every human or AI builder (Codex, Claude, Antigravity, Gemini, Grok and ChatGPT). Audit existing design tokens and rendered product first. Obtain visual direction approval before substantial new UI or redesign; passing engineering tests never constitutes design approval. Do not mark visual work complete without rendered evidence and explicit design sign-off. Existing security and release gates remain in force.

## Global Designer — reusable design support bundle
For a relevant visual design, login, dashboard, motion or generative UI task, also read [skills/global-designer/SKILL.md](skills/global-designer/SKILL.md). It routes to the existing premium, frontend, brand, growth and product-specific gates and selected repository-local upstream documentation. Design Memory stays owned by the premium gate. Upstream candidates requiring review are not installed automatically; no new canonical V1 skill or external action permission is created.

## Mandatory app-building foundation — security by design (all builders)
Before a new application, new integration, major feature or changed trust boundary, read [AIQ Truth-Driven Development](skills/aiq-truth-driven-development/SKILL.md), especially its Five Evidence Records gate and [TDD-004](skills/aiq-truth-driven-development/MEMORY.md). Map the five records to existing project-owned documents and tests: Security Rules, Login & Access Rules, Data & Privacy Rules, Threat Map, and Launch Evidence Checklist. Audit before coding; preserve existing controls and do not duplicate documentation if equivalent records already exist. Small changes may reference the existing baseline and update only affected evidence. Treat unknown/high-risk boundaries as STRICT and block unsafe public release until applicable critical evidence is verified. Read `auth-security`, product-local security rules, `testing-qa`, `deployment-production` and `launch-readiness` when relevant. For new AI models and providers also apply the [research-to-product adoption gate](skills/research-engines/SKILL.md) before selecting/installing a dependency. This is a required engineering process, not a certification, automatic installation or permission to deploy.
