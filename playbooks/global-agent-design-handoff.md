# Global agent design and collaboration protocol
Status: support playbook; preserves canonical 15 skills. Applies to Codex, Claude Code, Antigravity, Grok and future agents after explicit adoption.

## Shared context
Read AGENTS.md, github-agent-workflow.md, aiq-premium-experience-standard.md and only task-relevant canonical SKILL.md files. Record the shared repository commit SHA and target repository base SHA. Product rules and human approvals remain authoritative. If a skill path is missing, report it rather than inventing a replacement. Never put secrets, customer data or private project context in this public repository.

## Design direction
Use Apple Human Interface Guidelines (https://developer.apple.com/design/human-interface-guidelines/) as inspiration, not a license to copy Apple assets. Prioritize clarity, hierarchy, typography, spacing, accessible contrast, native-feeling interaction, restrained depth and motion. Glass is reserved for navigation or transient controls where it improves comprehension; provide opaque fallback, reduced motion and readable content. Use existing tokens and components. Preserve product identity. No arbitrary gradients, decorative card grids, overlapping panels or dead controls. Motion must communicate state, spatial continuity or feedback; use existing animation libraries before adding dependencies.

## Roles (defaults, not model capability claims)
Codex: visual implementation and screenshot-driven refinement.
Claude Code: UX concept, component architecture and independent critique.
Antigravity: integration, backend and implementation within approved design contracts.
Grok: creative exploration, campaign concepts and research with verified sources; code only when explicitly assigned.
Guardian: evidence review and release gate; Ulises owns final design and production approval.
Any agent can fill a role if its tools and demonstrated results qualify. One writer per file/worktree; reviewers do not silently rewrite.

## Shared handoff
Use a GitHub issue or PR in the appropriate access-controlled product repository as the asynchronous communication channel. Each handoff records task ID, assigned agent, status (READY / CLAIMED / REVIEW / BLOCKED / DONE), shared skill SHA, product base SHA, scope, owned files, acceptance criteria, evidence links, open risks, next agent and explicit completion condition. Claim before writing; if another agent owns the task, stop and coordinate. Use isolated branches/worktrees. No secrets or personal data in handoffs. Limit review to two rounds unless Ulises authorizes more. Do not claim agents are connected until each has demonstrated read/write access. No autonomous polling, paid API, MCP server or deployment is introduced by this document.

## Visual quality gate
Capture before/after screenshots at 390, 768 and 1440 CSS pixels and relevant real-device sizes. Exercise keyboard, touch, reduced motion, loading, error and empty states. Check overflow, clipping, overlap, contrast, focus and actual actions. Use Playwright where already available; attach sanitized evidence in the product PR. Review motion via recording or frame sequence when needed. A passing build is not design approval. If browser/device access is missing, mark visual verification BLOCKED. No production deployment without existing approval gates.

## Adoption
Keep this repository the canonical shared source; do not duplicate skill content into each agent's prompts. Each client needs a verified adapter or explicit startup instruction to load AGENTS.md and relevant files at a pinned revision. Codex and Claude entry points are AGENTS.md and CLAUDE.md respectively; Antigravity and Grok loading/access must be verified in their actual environments. Record adoption per client and product. Upgrade pinned revisions through reviewed changes. Evaluate optional third-party skills for license, provenance, conflicts and security before importing; no new canonical skill without explicit governance approval.
