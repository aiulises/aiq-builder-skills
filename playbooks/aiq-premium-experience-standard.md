# AIQ Premium Experience Standard — shared UI, UX, copy and layout playbook
Date: 2026-10-15 | Status: SUPPORT PLAYBOOK (not canonical Skill #16) | Applies to: AIQ apps when adopted by the product repository

## Philosophy
Human before technology. Premium = fewer decisions, clear next action, credible data, beautiful restraint and reliable behavior. Learn from competitors' workflows without copying copyrighted assets, layouts, source code or brand identity. Audit what exists before redesign. Preserve each product's own tokens and brand system. HairPlan-specific reference: `HairPlanPro/docs/product/SMART_MIX_COMPETITOR_UX_BENCHMARK_2026-10-15.md` on its documentation branch.

## 1. UI — visual consistency
- Design tokens for typography, colors, spacing, radii, shadows, focus, semantic states and motion; reuse existing components, never invent parallel systems.
- Clear hierarchy: one page goal, one dominant primary action, subordinate secondary actions; consistent alignment, padding and whitespace; avoid noisy card grids and fake luxury.
- Strong contrast and legibility in daylight, especially for numeric/measurement screens; do not communicate meaning with color alone.
- Responsive from narrow Android/iPhone to foldables, tablet/iPad and desktop/browser; account for safe areas, on-screen keyboard, zoom and touch.
- Use real product data or clearly labeled test fixtures. Never show fabricated activity, metrics, trust badges or Bluetooth status as live.

## 2. UX — interaction and complete flows
- Start from user task, context and time pressure. Progressive disclosure: show the next action, not every setting.
- Every visible control must have a real action or be clearly disabled with explanation. No dead buttons, fake confirmations or misleading mockups.
- Define loading, empty, success, validation, offline, denied, retry, timeout and error states. Preserve user work on navigation and interrupted sessions.
- Support accessible keyboard and screen-reader navigation, logical focus order, sufficiently large targets, reduced motion and visible feedback.
- Prefer minimum taps, safe defaults and undo where feasible. Do not make high-risk actions one-tap without review.
- Security UX: display which agent/tool acts, what data is involved and why; require human approval only at meaningful risk gates, never pretend that local/EU residency or compliance is verified.

## 3. Copy — words and content structure
- Danish-first plain professional language, short headings, specific verbs, labels matching the action and consistent terminology across screens.
- Screen pattern: **What is this? → What is happening? → What can I do next?** Help text only where needed. Explain failures and recovery in human language.
- Distinguish fact, estimate, AI suggestion and human-approved result. Measurements show units and source (live scale vs manual); timestamps and data provenance when relevant.
- No generic AI hype, unsupported superlatives, invented performance claims or faux urgency. Localization must preserve professional meaning and numeric conventions.
- Brand language is product-specific; HairPlan: 'More than a visit. A relationship.' / 'People · Hair · Intelligence.'

## 4. Layout and components
- Use a predictable page structure: context/header → essential status → main task/action → relevant details → secondary navigation.
- Stable placement for save, cancel, back, retry and destructive actions; do not hide critical controls in ambiguous ellipses.
- Cards should group related information; tables for comparisons; forms for real inputs; prominent figures for live measurements.
- Component states and semantics documented once, reused everywhere. No arbitrary pixel-perfect copying from competitors.

## 5. Agent review checklist: collect missing pieces first
For each page and flow produce a compact gap register with columns:
`Page/flow | User goal | UI | UX | Copy | Layout | Data/backend | Accessibility | Mobile/tablet/browser | Evidence | Status | Priority | Proposed minimal fix | Test`.
Use status **VERIFIED / PARTIAL / MISSING / UNKNOWN / LEGACY / DO NOT REBUILD**. Capture screenshots with consent and remove personal information. Review existing design system and route graph before suggesting new components. Rank security/data-integrity blockers ahead of cosmetics. Do not redesign every page at once.

## 6. Definition of done
- Every primary task is demonstrated end-to-end with real or explicitly marked synthetic data; API/auth/tenant checks included.
- All controls and error states are exercised, with reload/back/retry; unit/integration/device tests where applicable.
- Visual checks at mobile, tablet and desktop sizes, accessibility and language review, no overflow or clipped labels.
- Actual implementation evidence, not just screenshots/mockups; record before/after, defects, remaining limitations and owner approval.
- Follow target repo `AGENTS.md`, architecture rules and canonical Golden Path. No autonomous deployment or production changes.

## HairPlan addendum
Guided Smart Mix: client/service → formula → bowl → live/manual grams → Mix More → reweigh → measured/estimated consumption → journal → inventory. Differentiate mixed, remaining, removed from bowl, applied and waste; do not present ingredient-level applied quantities as directly measured if allocated proportionally. Keep COLOR / RESALE / TESTER-SALONBRUG inventory separate. Read HairPlan's detailed competitor benchmark before changing these screens.

## Governance
This is a reusable **support playbook**, not a new canonical skill. It does not supersede the 15-skill freeze, project rules or security P0. Update after validated lessons with explicit authorization; do not turn competitor observations into automatic BUILD instructions.

## 7. Founder intent → delivered experience (all frontend agents)
Apply this workflow regardless of model, editor, language or accent. Informal Danish, dictated text, typos and nontechnical wording are valid requirements; never discard an ambiguous phrase merely because there is no exact component name. Interpret in the current product context, map to existing terminology, and state reasonable assumptions. Ask only when ambiguity materially changes the outcome or risk. Keep previously approved constraints unless explicitly superseded. Do not silently turn a requested change into a suggestion or a future plan.

### A. Requirement intake and scope
- Convert the latest request and relevant prior decisions into short atomic IDs: requirement, intended user outcome, affected area + child surfaces, existing implementation, acceptance evidence, priority. Distinguish corrective work from future features. If a named area is broad, inventory its routes, tabs, nested controls, states and device-specific layout rather than editing its landing screen only.
- Keep a product-specific shared vocabulary/area map and one existing issue/ledger. Use current repo/branch and existing code ownership; preserve source, prior decisions and accepted exclusions. Do not copy full chat histories or sensitive data between tools.
- Tag each requirement NOT STARTED / IN PROGRESS / VERIFIED / BLOCKED / NOT APPLICABLE (reason). Unknown is not verified. Preserve unresolved items even if the founder asks a shorter follow-up.

### B. Execute one bounded slice
- One owner, one scoped change, actual before evidence. Reuse brand tokens, components and assets. Start with observed defects; test each relevant action and child state. Use design tools only if their output resolves a concrete gap. Do not equate a mockup with app implementation or add a new visual engine merely to achieve an effect.
- Evaluate actual rendered hierarchy, contrast, legibility, proportions, imagery/crops, icons, typography, material, loading, focus/interaction/motion, empty/error/disconnected states and responsive layouts. Test narrow container, not only viewport; use mobile/tablet/desktop and supported themes. Ensure data definitions and source freshness are truthful. Keep accessibility, safe actions and core workflows intact.
- Capture real before/after from the same synthetic scenario and dimensions. Short interaction clip proves opening/closing, motion and state transitions when relevant. Record automatic checks and visual approval separately. Real device/voice/external integration proof is separate from emulation/simulation.

### C. Reconcile before calling it done
- Compare the actual changed files and commits with the requirement ledger. Each requirement needs a result and evidence pointer, or an explicit gap with blocker. Do not claim a feature exists because it was planned, a doc was committed, or a test passed for an older candidate.
- Report distinct milestones: DOCUMENTED, CODED, BUILD/TEST VERIFIED, VISUALLY VERIFIED, FOUNDER APPROVED, DEPLOYED AND LIVE VERIFIED. A later milestone is not implied by an earlier one. Do not state "finished", "live" or "complete" unless the corresponding proof exists.
- A green CI result does not approve aesthetic quality. Founder feedback on the actual app overrides aesthetic proposals; a rejection remains open until fixed and reviewed. No production deployment without separate authorization.
- Final cross-area reconciliation: compare all accepted requirements and ledger rows with the actual candidate; list scope gaps, any known regressions and precise next slice. Do not end prematurely merely because the first page looks polished. Do not start new scope that would obscure outstanding acceptance.

Minimal handoff: product + requirement/packet ID + current commit + intended outcome + changed paths + evidence + remaining status. Short founder prompts refer to the product's area map and ledger; no repeated long design prompts required. This is an extension of the existing playbook, not a new canonical skill.

## 8. Screenshot-to-delivery protocol (all agents)
Treat founder screenshots, annotated photos and screen recordings as first-class requirements, regardless of which agent received them. Do not silently discard attachments or treat them as decoration. A screenshot can be a defect report, design reference, requested modification or comparison; classify intent from the accompanying conversation and label uncertain interpretations.

For every attachment:
- Assign evidence ID; record date, surface, theme/device/viewport if known, source (actual app vs mockup/reference), observed issue, founder intent, expected result, and matching requirement/packet. Identify exact screen/component/CSS via current code and browser where possible. Distinguish observed pixels from hypothesized root cause.
- Preserve authorized, sanitized evidence in the product's approved private evidence location; do not upload client screenshots, secrets or PII to a public repo or third-party agent. If attachment bytes are not available in the current agent, store a safe reference and concise observation, mark unavailable, request only the missing evidence when required. Never invent a screenshot or claim another agent sees it.
- For a defect, reproduce on actual runnable app and capture equivalent before/after at same viewport/theme/data. For a design reference, extract hierarchy, typography, spacing, material, color, icon, imagery and behavior; verify that changes are in actual runtime components. A static concept is not proof.
- Resolve layout, hierarchy and functionality first; then apply approved material, depth, transitions and microinteractions. Effects must improve comprehension, respect reduced motion, and never obstruct controls. Record an actual interaction clip when motion is requested; screenshots alone cannot prove motion or real voice.
- Compare against founder attachment and approved brand reference; explicitly list every screenshot item resolved, outstanding or blocked. Update the shared issue/coverage ledger, include evidence references and exact commit. No visual completion on mockups alone; no production deployment without authorization.

Cross-agent handoff: share only an authorized evidence reference plus evidence ID, observed issue, desired outcome, changed paths and acceptance status. Do not transfer full chats or raw private attachments without permission. Receiving agent checks whether referenced image is accessible, and never assumes it has the original attachment. 

## 9. Visual workflow harness
The workflow is an evidence chain with an explicit gate, not a promise of autonomous execution. One owner per task. The shared issue and coverage ledger persist across tools.

```mermaid
flowchart TD
 A["Founder: mål + screenshot"] --> B["Fortolk: krav og område"]
 B --> C["Kortlæg: kode + baseline"]
 C --> D["Ret: layout og funktion"]
 D --> E["Finish: glas, grafik, motion"]
 E --> F["Test: app + enheder"]
 F --> G{"Opfyldt og visuelt godkendt?"}
 G -->|Nej| H["Registrér gap og ret"]
 H --> D
 G -->|Ja| I["Godkendt kandidat"]
 I --> J{"Særskilt release-GO?"}
 J -->|Ja| K["Deploy + live kontrol"]
 J -->|Nej| L["Bevar kandidat"]
```

| Stage | Required artifact | Stop condition |
|---|---|---|
| Input | requirement ID, screenshot reference, intended result | unclear material intent or unavailable essential evidence |
| Setup | current SHA, owner, paths, baseline, child-control inventory | conflicting work or missing safe test path |
| Build | scoped diff, reused design tokens, actual working UI | incomplete controls or functional regression |
| Visual finish | same-scenario before/after, motion clip where relevant | layout, contrast, imagery or interaction mismatch |
| Validation | build/tests, viewport/theme matrix, explicit unknowns | failed checks or missing evidence |
| Acceptance | founder decision, remaining gap ledger | rejection/unknown; return to responsible slice |
| Release | separately authorized deployment and live proof | no approval, failed smoke check; follow rollback rules |

Handoff contains only product, packet ID, baseline/current SHA, requirement IDs, evidence references, result, blockers and next authorized step. Keep this compact to reduce token duplication. Do not automatically start agents, buy tooling, send private data or deploy merely because a diagram says so.

Visual reference: [Founder workflow infographic](aiq-founder-workflow-harness.svg). Agent handoff: [structured JSON template](visual-requirement-handoff.template.json). The SVG is a human-readable diagram, not an app screenshot; the JSON is a template, not automation or verified execution. Keep actual task evidence in the product's existing ledger.

## 10. Privacy, security and AI governance in the workflow
For each UI or agent workflow, include privacy/security and applicable EU obligations in acceptance from intake through release, not as cosmetic labels. This is a design/engineering review checklist, not a legal determination or certification.

- Intake: identify purpose, data categories, controller/processor roles, applicable lawful basis and permissions. Consent is not the universal lawful basis. Where consent is relied upon, record specific informed choice, evidence and withdrawal; distinguish service data, optional photo/voice processing, sharing and marketing. Do not bundle optional consent or imply that a checkbox by itself establishes compliance.
- Design: clear language, accessible controls, minimal necessary data, honest AI disclosure and source/uncertainty indicators; do not hide privacy/withdrawal or safety controls behind effects. Identify relevant EU AI Act duties by role/use case, including applicable transparency under Article 50; do not assume risk classification or applicability without review.
- Pipeline: enforce authorization and tenant separation at retrieval, model context, tool use, and outputs. Minimize provider payload, identify processor and transfer arrangements, retention/deletion and audit; no secrets in prompts, screenshots or shared memory. Human approval for sensitive/authoritative actions as applicable.
- Verification: test consent refusal/withdrawal, permission denial, tenant separation, data deletion and safe failure where relevant; retain sanitized evidence and unresolved legal/technical gaps. Never mark compliant based on documentation or a successful demo.
- Governance: ISO/IEC 27001:2022 (information security management) and ISO/IEC 42001:2023 (AI management) are reference frameworks. Record risk owner, control, evidence and review cadence. No claim of certification without verified certificate; no claim of GDPR/AI Act compliance without applicable assessment.
References: [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) (especially Arts 5, 6, 7, 25, 28, 32); [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689); [ISO/IEC 27001](https://www.iso.org/standard/27001); [ISO AI/security management package](https://www.iso.org/publication/PUB200427.html).
