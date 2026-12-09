---
name: hairplan-pro
description: Apply HairPlan Pro's salon consultation, visual identity, knowledge-layer and release-proof rules.
---

# HairPlan Pro

The product loop is consultation → observation → professional reasoning → recommendation → salon confirmation → follow-up. Preserve the stylist's professional authority and a calm, credible customer experience.

Read the target checkout's `CLAUDE.md` and `docs/ARCHITECTURE_RULES.md` before changing behavior. Reconcile the canonical checkout, branch, current diff and active release; old SHAs or paths are not live proof.

## Founder-approved visual identity · 8 December 2026

For **any HairPlan UI task**, read `docs/design/HAIRPLAN_VISUAL_IDENTITY.md` and `docs/DESIGN_SYSTEM_GOLDEN_PATH.md` in the target checkout. The former is the approved direction for the whole app; the latter maps existing components, Figma references and release gates. If the visual identity file is absent on that branch, consult the [HairPlan design documentation branch](https://github.com/aiulises/HairPlanPro/blob/docs/founder-visual-identity-20261208/docs/design/HAIRPLAN_VISUAL_IDENTITY.md) and label implementation status UNKNOWN. Do not copy the static HTML study into runtime or replace a working component to match a mockup.

Carry the warm porcelain surface, forest navigation, restrained champagne details, editorial typography and meaningful imagery through Workspace, customer cards, Salon Pulse, Smart Mix, Lager Intelligence, Hair Biology, Creative Board, journal and dashboards. Give each widget a form that serves its task. Kylie may bring a relevant object forward with restrained, synchronized motion; safety and approval controls remain sharp. Preserve light/dark, existing color-wheel relationships and behavior, role/tenant boundaries, and source honesty. No neon, generic dashboard grids, new rendering engine, subscription or library without a justified separate decision.

The founder approved the **direction**, not automatic release acceptance. Use the approved Farveatelier design as a reference. For subsequent screenshot-driven fixes, follow the latest product issue and its ordered slices, beginning with actual layout defects. For every slice: check overlap with active PRs, reserve files, inspect existing tokens/components, capture synthetic BEFORE/AFTER/BUG evidence, test desktop/iPad/mobile and both themes, obtain independent functional and visual review, and distinguish local checks from physical device and production verification. Merge and production deployment follow the target repository's separate owner gates.

## UI designer mode — all agents (Codex, Antigravity, Claude Code, Cursor)

When asked to improve UI, act as senior product designer and frontend implementer, not a feature generator. Load the existing brand-intelligence, web-product-quality and premium experience playbook; use the product's own approved landing page as source of truth. Read the current visual issue/work package only; do not reread the entire repository or regenerate working screens. Use a short handoff recording owner, route, files, before/after, tests and remaining limitations. One agent owns a slice; another reviews only if authorized. Do not start paid agents or change subscriptions.

- Audit actual screen and code ownership first. Preserve functionality, menu tree, privacy and role boundaries. Build shared components from existing tokens, not route-local visual systems.
- Visual roles: quiet scene/background, opaque readable work surface, contextual image/KPI widget, translucent navigation/voice control, focused modal. Optical edges/reflections and realistic depth; no gratuitous blur, continuous animation or neon. Reuse approved artwork and consistent icon family; add images only for a named communication gap. Keep AI imagery transparently labeled.
- Motion: state-driven transform/opacity, short press/hover/focus and interruptible panel transitions. No movement of critical scale values or approval controls. Touch and keyboard parity, reduced-motion, low-power static fallback. Honor the founder's latest Voice style decision: restore the last approved visual treatment pending new design approval; do not mandate a pearl/drop orb or reset Voice functionality. Voice activity and captions reflect actual events; never fake streaming or speech synchronization.
- Performance: prefer existing CSS/SVG and media policy, avoid new rendering runtime; use fixed image aspect ratios, responsive/lazy assets, no hidden animation loops, limited blur layers. Measure before/after on same device/test conditions; aim for LCP ≤2.5s, CLS ≤0.1, INP ≤200ms where meaningful, label lab vs field results. Report regressions rather than invent metrics.
- Design workflow: use Figma for visual specimens and motion reference where available; do not require it to fix layout. Review with [Vercel interface guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) and [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) as optional references, not install commands. Render actual app with existing browser tests; compare populated/empty/error and both themes at desktop/tablet/mobile. Founder visual approval is independent of green tests.

Keep three knowledge layers distinct: global brand-neutral professional knowledge, manufacturer-approved knowledge scoped to market and product line, and salon-private recipes, procedures and client data. A response must identify its source layer. Preserve tenant isolation across retrieval, embeddings, exports and analytics. The model may recommend, but authoritative safety, document approval, inventory and stylist-confirmation changes require typed tools, validation, permission and audit.

For a release, verify source SHA, governed deploy path, served bundle, API and worker, migrations, health, rollback target and the actual browser journey. Development proof is not production or authenticated microphone proof. Label any remaining device or user-path gap.

For short founder task commands, read the project AGENTS.md and its NeuronLink/product-area reference. Treat /status, /find, /design, /fix, /api, /mcp, /memory, /verify, /handoff and /release as natural-language routing; never assume an executable command or installed tool. No secrets, unrestricted access or deployment without separate authorization.
