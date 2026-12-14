# AIQ Premium Product Gate · Design MEMORY.md

**Purpose:** Portable, version-controlled design memory for every AIQ builder (including Astra, Antigravity, Codex and Claude Code). Companion to [SKILL.md](SKILL.md) and the [premium experience standard](../../playbooks/aiq-premium-experience-standard.md). Not a separate design system, canonical skill, model-training process, installation instruction or implementation/release authorization.

**Provenance:** Founder design direction and reference discussions, 2026-12-14. Reference videos/images were inspected as visual inspiration; their exact implementations, licenses and audio were not independently verified. No reference media or personal/customer/account information is stored in this public repo. Proposed effects and themes are not claimed as live, independently tested or visually approved.

## D-001 · One product, many materials
**Status:** FOUNDER DIRECTION / PROPOSED DESIGN CONTRACT.
- Preserve the existing app appearance and information architecture; improve typography, optical alignment, rhythm, fine outlines, material realism and purposeful transitions rather than rebuild. Keep existing functions, semantic domains, control locations, accessibility, permissions, state and localization.
- HairPlan example: Space White (clean white/optical glass, fine cool silver edge), Bohemian Sand (warm beige, satin champagne, understated organic texture) and Obsidian Black (deep black, glass, restrained metallic reflection). These are candidate material directions, not three separate apps; align to existing Ivory/Black tokens first and propose Sand as a preview only, pending owner approval. Other AIQ products retain their own identity.
- Keep actual pigment hues, measurement/status semantics, QR legibility and accessible contrast independent of the decorative theme. No blanket ban on cream backgrounds, italic type, cards, badges or status dots: remove them only when redundant. Avoid gratuitous arrows, eyebrows, ornamental badges, random sparkle icons, fake stats, gradient glow, cookie-cutter icon grids and gratuitous fade-ins.

## D-002 · Cinematic brand moment versus practical work
**Status:** FOUNDER DIRECTION / PROPOSED.
- Public hero, optional demo and login: one original focal object, deliberate scale and strong typography, purposeful negative space, directional studio light, grounded shadows, one restrained material sweep or float; a clear action. Empty space is a composition tool, not a universal percentage requirement for dashboard screens.
- Login can use an owned, silent short film or poster behind the existing form, a subtle optical depth layer, restrained brand reveal and an accessible stable form. Existing email/password or other sanctioned login behavior and controls must be immediately usable; never block them with video, alter authentication, capture credentials, inject third-party tracking or add new secrets. Respect data-saving and reduced-motion preferences; pause unloaded/offscreen/hidden video and provide a static poster/error fallback. Local branded assets first.
- Product workspace: keep content legible, daily-use tasks efficient, keyboard/touch primary; avoid full-page scroll choreography, constant decorative movement and artificial delays. Optional original sound for brand presentations or explicitly enabled meaningful cues; no autoplay audio or sound on every menu hover. Preserve mute controls.

## D-003 · Four functional motion layers
**Status:** DESIGN RULE / PROPOSED.
| Layer | Purpose | Example / constraint |
| --- | --- | --- |
| Material | Physical credibility | Matte stable content, clear/frosted interaction surfaces, hairline rim, layered light/reflection; never obscure text or controls. |
| Presence | Honest feedback | Existing brand loading mark, animated scissors, waveform/glass orb reflect real waiting, mic, transport, tool and speaking states. Static when idle, muted, failed or reduced motion as applicable. |
| Intelligence | Explain actual information | Trusted widgets show real case data, verified formulas, actual values and current lifecycle states; show unknown/stale clearly. |
| Spatial focus | Attention without interruption | Shared-element menu marker, anchored reveal, subtle selective dimming or focus change; preserve close/back/stop and active work, don't blur safety information. |

Motion vocabulary and approved-use candidates: liquid cursor reveal (owned brand images or before/after with non-hover alternative); magnetic/shared-layout menu marker (hover/focus/press, selected state remains clear); clip-path reveal (optional explanatory widget or presentation); shrink header (gain working space without hiding actions); snap/stack (education panels with accessible controls); count-up (real measured values only, final value available to assistive tech); 3D product flip (owned web membership card or product, not a promise of native wallet customization); 3D fly-through, object momentum, particle transformation, genie scroll, tunnel and cylinder carousel (defer to optional contained media/education prototype when valuable, not operational navigation). Avoid copying another site's assets, code, exact interface or brand.

## D-004 · Real-time generative UI, not scripted demos
**Status:** PRODUCT REQUIREMENT / EXECUTION NOT VERIFIED.
- Reuse the existing typed agent action and widget registry, active authorized case/context, deterministic domain and data providers, and existing UI renderer. Agent selects relevant widgets, composition and allowed actions; factual values come from validated sources. No arbitrary HTML/JS, free DOM control or autonomous consequential actions.
- The same useful educational widgets should be available manually and through authorized conversational control. Update or focus them as a question changes; preserve context and handle interruption, stale/unsupported tools and close/minimize. Only confirm actual rendered execution; requested/accepted by server is distinct from UI executed. Do not simulate streaming, microphone activity or clinical/professional outcomes as fact. Test actual integration after resolving current reliability defects before expanding effects.
- Daily briefing: use the existing authorized overview/activity sources and show freshness; appointments, timers, availability and counts only if actually available. No invented agenda, activity, ROI or progress.

## D-005 · Build tools and reference shortlist
**Status:** PUBLIC REFERENCES REVIEWED AT DISCOVERY / NOT INSTALLED OR LICENSE-APPROVED HERE.
- [Emil Kowalski design engineering skills](https://github.com/emilkowalski/skills): animation construction, opportunities, review and removal; use the exact relevant reviewed skill at a pinned commit.
- [Impeccable](https://github.com/pbakaus/impeccable), [Anthropic frontend design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [Vercel agent skills](https://github.com/vercel-labs/agent-skills): critique, distinctive product identity, React/performance/accessibility guidance. Respect source terms.
- [Figma MCP motion handoff](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/) and [generative shaders](https://developers.figma.com/docs/figma-mcp-server/generative-plugins-and-shaders/): design-time motion/keyframe and shader reference; optional design canvas/MagicPath for interactive prototypes. Verify account access, beta/version and export rights; not an automatic production dependency.
- Prefer existing CSS transforms/opacity and product timing tokens; [Motion](https://motion.dev/docs/react-gestures), [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) and [Codrops shader/DOM study](https://tympanus.net/codrops/2026/10/21/atelier-ui-webgl-dom/) are optional research/implementation candidates. Audit current dependencies, licenses and measured performance before adding anything. Use WebGL/Three.js for a justified contained spatial instrument or a background, with static fallback and no perpetual GPU workload.
- Blender/Python for owned 3D scenes, materials and offline video/image renders; [Blender community MCP](https://github.com/ahujasid/mcp-for-blender) is optional third-party code with broad execution capability, not an official Blender Foundation integration. Prefer local scripts and an isolated workspace; require code review, pinned version, least privilege and explicit permission before installing an addon/server. [Remotion agent skills](https://github.com/remotion-dev/skills) for controlled film composition, subject to license review.
- [Higgsfield Happy Wan video API](https://open.higgsfield.ai/models/alibaba/happy-wan/text-to-video/api-reference) is a candidate film-generation tool, not a runtime requirement. Verify the current model catalogue, consent/rights for assets, authorization, output format, exact cost and credit budget before submitting one short test. Do not upload case/client data, include real account details in memory, or assume a model can be accessed from another agent. Existing video/picture assets or Blender renders may suffice.

## D-006 · Small design jobs and proof
**Status:** PROPOSED EXECUTION ORDER, NOT A BACKLOG OR GO.
1. Audit actual baseline and inventory current states/assets/skills; identify existing versus missing wiring and one concrete user-facing benefit.
2. Preview one approved screen with material variants; validate visible quality before new theme adoption. No parallel design system.
3. One navigation/microinteraction slice: pointer, touch, keyboard and reduced motion; preserve selected/active state.
4. One honest loading/agent-status slice; do not manufacture intermediate progress.
5. One cinematic login/media slice preserving auth, immediate form use and static fallback.
6. One validated agent/widget focus slice, after real action pipeline verification; no new features or simultaneous rollout.
7. Record same-scenario before/after, actual interaction clip, exact candidate, used sources, data state, limitations and next checkpoint. Test responsive mobile/tablet/desktop, supported themes, split/narrow views, reduced motion, keyboard/focus, contrast, interruption/reload, slow/offline paths, layout shift and CPU/GPU/render budget. No green-unit-only visual approval. A short timebox is a review checkpoint, not a promised delivery or reason to skip QA.

Product-local AGENTS.md, approved design system, UI coverage ledger, security, release and data authority rules remain authoritative. No production writes, unreviewed dependency install, API spend, merge or deployment solely from this memory.
