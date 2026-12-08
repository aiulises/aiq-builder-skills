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

The founder approved the **direction**, not automatic release acceptance. Start with Farveatelier as the reference implementation, then move in small, reviewed slices. For every slice: check overlap with active PRs, reserve files, inspect existing tokens/components, capture synthetic BEFORE/AFTER/BUG evidence, test desktop/iPad/mobile and both themes, obtain independent functional and visual review, and distinguish local checks from physical device and production verification. Merge and production deployment follow the target repository's separate owner gates.

Keep three knowledge layers distinct: global brand-neutral professional knowledge, manufacturer-approved knowledge scoped to market and product line, and salon-private recipes, procedures and client data. A response must identify its source layer. Preserve tenant isolation across retrieval, embeddings, exports and analytics. The model may recommend, but authoritative safety, document approval, inventory and stylist-confirmation changes require typed tools, validation, permission and audit.

For a release, verify source SHA, governed deploy path, served bundle, API and worker, migrations, health, rollback target and the actual browser journey. Development proof is not production or authenticated microphone proof. Label any remaining device or user-path gap.
