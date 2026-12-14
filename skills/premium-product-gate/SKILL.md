---
name: premium-product-gate
version: 1.0.0
owner: global-aiq
purpose: 9-stage quality ladder enforcing intentional, accessible, high-performance UI/UX and eliminating generic AI slop.
---

# AIQ Premium Product Gate

## WHEN TO USE
- Before marking any frontend screen, user interface, or client-side flow ready for production release.
- When evaluating UI hierarchy, touch target ergonomics, contrast ratios, skeleton loaders, or Core Web Vitals.

## WHEN NOT TO USE
- For pure backend service APIs without user-facing surfaces.

## REQUIRED INPUTS
- Target screen / component code.
- Rendered DOM tree and CSS stylesheets.
- Target platform identifier (`web` | `ios` | `android` | `pwa` | `extension`).

## PROCESS: THE 9-STAGE QUALITY LADDER
Ascend through all 9 stages sequentially:
1. **Functional:** `[ENGINEERING BEST PRACTICE]` 100% tests pass; all buttons, tabs, links, and form handlers are wired. Zero dead controls (`href="#"`).
2. **Secure:** `[SECURITY STANDARD]` Zero exposed secrets in client assets; strict tenant/user boundary enforcement.
3. **Platform Correct:** `[OFFICIAL REQUIREMENT]` Respect platform requirements (e.g. native back gestures on Android; safe area insets on iOS).
4. **AIQ Premium UX:** `[AIQ RULE]` Intentional spatial rhythm; one primary job per screen; progressive disclosure; zero generic purple gradients or random sparkle icons.
5. **Mobile Quality:** `[AIQ RULE]` Thumb-zone primary actions; safe area padding (`env(safe-area-inset-*)`); dynamic viewport height `100dvh`.
   - `[HEURISTIC]` Touch hit targets recommended ≥ 48px (44pt Apple, 48dp Android). Recommended max 5 items in bottom navigation.
6. **Accessibility:** `[SECURITY STANDARD]` WCAG 2.2 AA compliance: contrast ratio ≥ 4.5:1 for body text (3:1 for large text/icons); VoiceOver accessibility labels on icon buttons; keyboard focus rings (`:focus-visible`).
7. **Performance:** `[ENGINEERING BEST PRACTICE]` Core Web Vitals: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1. Layout-matching skeleton loaders mandatory to eliminate layout shift during data fetch.
8. **Analytics:** `[AIQ RULE]` Key user milestones emit typed events conforming to the Universal Event Contract.
9. **Release Ready:** `[ENGINEERING BEST PRACTICE]` Device smoke test executed; deployed Git SHA tagged.

## STRUCTURED OUTPUT
```text
AIQ QUALITY LADDER SCORECARD:
  1. Functional:       PASS
  2. Secure:           PASS
  3. Platform Correct: PASS
  4. Premium UX:       PASS
  5. Mobile Quality:   PASS (Heuristic: 4 bottom tabs, primary CTA in thumb zone)
  6. Accessibility:    PASS (Contrast 6.2:1, ARIA tree complete)
  7. Performance:      PASS (LCP 1.8s, CLS 0.02, Skeleton loaders verified)
  8. Analytics:        PASS (Event: scan_viewed emitted)
  9. Release Ready:    PASS (Smoke test verified on device)
OVERALL: PASS
```

## FAILURE CONDITIONS & HEURISTIC INVARIANTS
- `[SECURITY STANDARD] [BLOCKER]` Client bundle leaks secret keys; unauthenticated cross-tenant data visible.
- `[ENGINEERING BEST PRACTICE] [BLOCKER]` Dead buttons, broken routes, or uncaught JavaScript exceptions.
- `[OFFICIAL REQUIREMENT] [BLOCKER]` Text contrast < 3:1 (illegible text); content obscured by device notches.
- `[AIQ RULE] [FAIL]` Bare spinner or blank white canvas on primary screen (skeleton loader missing).
- `[HEURISTIC] [WARNING ONLY]` Bottom navigation has 6 items instead of 5; primary button is outside bottom 40% thumb zone; LCP is 2.8s. **(Heuristics must NEVER block a release).**

## APPROVAL LEVEL
- **YELLOW**: Requires design / UX lead sign-off before public release.

## VERIFICATION
- Test script: `bun test test/premium_quality_gate.test.ts` scanning DOM for dead links, missing aria labels, and contrast ratios.

## DEPENDENCIES
- `universal-event-contract` (for stage 8).
- `brand-intelligence` (for stage 4 aesthetics).

## SOURCE REFERENCES
- `SRC-APPL-HIG-TOUCH`: [Apple HIG Hit Regions](https://developer.apple.com/design/human-interface-guidelines/buttons)
- `SRC-M3-TOUCH`: [Material 3 Accessibility](https://m3.material.io/foundations/accessible-design/accessibility-basics)
- `SRC-W3C-WCAG`: [WCAG 2.2 Level AA](https://www.w3.org/WAI/WCAG22/quickref/)
- `SRC-W3C-CWV`: [web.dev Core Web Vitals](https://web.dev/articles/vitals)

## LAST VALIDATED & REVALIDATION TRIGGER
- **Last Validated:** 2026-09-23
- **Revalidation Trigger:** Major W3C accessibility revision or updated mobile OS design guidelines.

## Founder design quality gate — mandatory before BUILD and before release
Apply this gate at design inception, not only after implementation. For substantial new UI or redesign, present high-fidelity visual proposals and obtain explicit owner/design-lead approval before implementation. At completion require separate visual acceptance based on actual rendered screens and interaction recordings. A green test suite cannot substitute for this approval. Missing approval or evidence is BLOCKED, not PASS. This is an AIQ approval rule, not a heuristic or external platform requirement.

Use the existing premium experience playbook for visual craft, spatial motion, voice-first interactions and evidence requirements. Reuse product components, tokens and state; do not introduce parallel engines or dependencies without justification and approval. Preserve security, accessibility, data truth and device performance. Technical prototypes are evidence only, not approved visual deliverables.

## Living interface & spatial motion — founder design memory
Before planning motion, themed materials, animated login, dashboards, or agent-driven visuals, read [MEMORY.md](MEMORY.md) alongside the existing premium experience playbook and target product's UI rules. This is a shared craft reference and design review requirement, not a new canonical skill or feature authorization.

- **Reuse first:** inspect the actual current product, components, token system, motion policy, media assets, render budget, agent action registry and coverage ledger. Preserve product identity, workflow, permissions, data and navigation. Material/theme variants must share functional behavior. No template-looking redesign or independent motion engine.
- **Distinctive craft:** remove redundant visual decoration and generic AI patterns only when they add no meaning. Use coherent typography, optical alignment, intentional negative space, crisp fine lines, restrained material depth, one focal point and physically plausible light/shadow. Preserve legitimate status indicators, meaningful labels and approved brand typography.
- **Functional motion:** keep working surfaces stable. Use the four layers (material, presence, intelligence, spatial focus) selectively; bind dynamic effects to real UI, data or agent events. Cinematic video, large typography and experimental scroll effects belong primarily in public presentation, optional demo or login backgrounds; never delay sign-in or an operational action to play an intro.
- **Generative UI:** the agent selects only authorized typed widget/action payloads from the existing registry, deterministic sources determine facts, and trusted rendering performs the presentation. A widget action is not executed until the UI confirms it; support interruption, manual control and reduced motion. Never fake progress, activity, measurements or provider capability.
- **Tools and gates:** prefer existing CSS/React/Canvas/WebGL and owned assets; audit and pin external skill repositories, licenses and dependencies before adopting them. Design/prototyping connectors and offline video/3D rendering are optional build-time tools, not production agent privileges. No cost, uploads to third-party generators, installation, new permission, auth change, merge or deployment from this skill alone. Ship one bounded visual slice at a time, with actual before/after interaction evidence and current design approval. If a reliability or safety blocker exists, address that dependency before expanding the UI.

## Scroll, ethical conversion and widget coverage gate
For any scroll/theme, public landing, onboarding, dashboard or widget design packet, read [MEMORY.md](MEMORY.md) D-007–D-009. Coordinate with [growth-marketing](../growth-marketing/SKILL.md) and the product-owned route/component/state coverage ledger rather than starting a parallel matrix.

- **Scroll is navigation first, storytelling second.** Choose a pattern for a specific user job and surface. Preserve native scrolling, reading order, keyboard/touch access, reduced motion, stable input and safety controls. Use cinematic scroll on a public/optional presentation where it is useful, not automatically in operational screens. Theme changes may change materials, not action behavior or information semantics. Verify feature detection, mobile/browser performance and static fallbacks.
- **Ethical sales psychology.** Help the right person recognize a relevant problem, understand the supported value, see credible evidence and confidently choose the next action. Use a concise problem/outcome headline, a clear primary CTA, minimal purpose-bound form steps, truthful proof, necessary navigation/disclosures and an honest post-submit next step. Do not fabricate results, availability, urgency, reviews, savings or response times; do not obscure prices, commercial relationships, consent, accessibility, exit or cancellation. Conversion hypotheses require user tests and actual events/outcomes, not aesthetic confidence.
- **Widget coverage.** Each changed widget (including visualizations, loaders and agent-driven surfaces) must have a stable ID, primary user job, canonical source/component, authoritative data and freshness, permitted inputs/actions, interaction/motion trigger and stop conditions, theme/device/fallback/error states, accessibility, measurement and evidence. Apply the existing widget registry/coverage ledger, with one authoritative data owner; unknown is not verified. Reuse before building; do not let inferred or simulated data pass as actual operation. No widget or campaign may trigger unauthorized external action.

Deliver one bounded reviewable slice at a time. Visual approval, behavioral verification and applicable security/data/release gates remain separate.

## Optical glass craft — distinguish refraction from frosting
Apply [MEMORY.md](MEMORY.md) D-010 when reviewing a proposed optical-glass surface. Select the least costly suitable existing product material, and distinguish physically inspired backdrop refraction from plain CSS blur. Keep HTML controls, labels, focus, measurement and safety content outside the visual-distortion layer. Test clear, frosted and solid fallback with owned static and moving backdrops; compare actual rendering, legibility, interaction and performance. Use optical glass selectively on the approved interaction layer, not all content. Review/pin any third-party renderer or skill before adoption; no third-party script, DOM capture or credential sampling on authentication surfaces. No library installation or deployment is authorized by this reference.


For practical glass control patterns, consult [MEMORY.md](MEMORY.md) D-011. Map candidate motion to an existing semantic control and verified event before styling it. Reuse native/accessible switch, select, slider, stepper, search, list, dock and dialog behavior; a glass or shader layer must not replace those semantics. Transfer, access, upload and confirmation effects communicate actual outcomes only. Prioritize three small control families over a global component-library rewrite.


For state-transition microinteractions (confirmation, save/download, rating, verification, voice call), apply [MEMORY.md](MEMORY.md) D-012. Animate the actual state change using the existing semantic control and authoritative result, never simulate security, progress, a received call, feedback or successful persistence. Render confirmation/error/cancel and accessible non-motion states with the same truthful meaning. No biometric or OTP capability is implied by visual inspiration.


For compact visual state morphs and optional Lottie assets, read [MEMORY.md](MEMORY.md) D-013. Prefer existing CSS/shared-layout React transitions for actual controls; reserve reviewed locally hosted animation assets for decorative feedback. Advance semantic state immediately on the authoritative event, not on an animation's completion. Do not add OTP/login capabilities from a demonstration.

## Creative effects lab — reuse first, not reuse only

Read [Design Memory D-015](MEMORY.md) for founder-approved creative scope. Original visual effects, new interaction treatments, and new small presentational components are encouraged within an approved bounded design packet where no suitable existing primitive expresses the intent. Reuse functional state, semantic controls, tokens, brand, security and data contracts first; do not force every novel visual into an unsuitable old effect. Build isolated visual experiments using the lightest owned tools, compare alternatives against actual product workflows, and present rendered evidence. Tiny CSS/timing refinements within the approved packet may be iterated without a new scope approval for each property. New product features, new runtime engines/dependencies, material/auth/security changes, external data/uploads/spend, broad redesign or release still need applicable review/approval. Do not copy proprietary interfaces, reference media, third-party code, logos or branding. The founder wants recognizable high-end original quality, not generic decoration or spectacle on work-critical surfaces.
