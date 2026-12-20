# AIQ Product Engineering System

Read the relevant `skills/*/SKILL.md`, `project-skills/*/SKILL.md` and playbook for the requested task. The target product repository's current rules and the user's instructions take precedence.

Audit before building. Identify canonical checkout, branch, status, diff, architecture, owner and data source. Classify existing pieces as ALREADY EXISTS / PARTIAL / MISSING / LEGACY / DO NOT REBUILD. Reuse and connect first.

Keep one authoritative source per fact. Separate AI inference from persisted truth, test output from deployment, and deployment from user-visible proof. Preserve user edits and use isolated worktrees for simultaneous writers.

Do not commit, push, deploy, publish, send customer messages, spend money or change external automation without explicit authority for that action. Report the exact proof and remaining gap.

For cross-repository sequencing, quality and proof gates, consult [AIQ Cross-Repo Agent Quality Gates](playbooks/AIQ_CROSS_REPO_AGENT_QUALITY_GATES.md) **after** the target repo's own instructions. Do not load every skill or override canonical V1 skill ownership.

Before installing third-party agent skills or adding an agent sandbox to Hetzner, follow [NVIDIA SkillSpector/OpenShell security adoption runbook](playbooks/NVIDIA_SKILLSPECTOR_OPENSHELL_HETZNER_SECURITY.md). Scan before install, pin provenance, stage in isolation, review privacy, and require owner GO for production.

For folder organization, agent context efficiency and model-independent handoffs, discover [Folder-first context](skills/aiq-folder-first-context/SKILL.md) only when relevant. It is a support skill, not a new canonical V1 skill; use the existing router and applicable product rules.
