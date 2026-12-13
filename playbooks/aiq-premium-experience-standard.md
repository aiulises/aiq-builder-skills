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

## 7. Founder visual craft standard — global AIQ
Aim for the refinement of premium industrial product design: deliberate typography, optical alignment, generous whitespace, coherent proportions, restrained color, crisp scalable graphics, subtle shadows and authentic material depth. Apple Human Interface Guidelines and visionOS are references for clarity and spatial hierarchy, not permission to copy assets or branding. Adapt to each product's identity and users. Glass is optional and purposeful; never sacrifice contrast or responsiveness. Avoid generic vibe-coded aesthetics: neon glows, decorative colored borders, gratuitous gradients, tiny technical labels, noisy cards, fake holograms, random icons and cheap-looking diagrams. Keep architecture labels out of customer UI.

For professional scientific graphics, use precise scalable vector geometry or appropriately high-resolution assets, clear labels and verified domain relationships. Never fabricate scientific outcomes. For voice-first products, JARVIS is a metaphor for contextual intelligence, not a visual theme. Motion should direct attention, explain a concept or confirm an action. Use existing state and real events; never fake voice synchronization. Keep stop, close, safety warnings and live measurements visible and accessible. Honor reduced motion, interruption and manual fallback. Prefer lightweight native CSS/SVG and existing components over a parallel engine.

Before substantial UI work, audit the current product and design system, then present high-fidelity light/dark proposals where supported, at mobile, tablet and desktop sizes. Obtain owner/design-lead approval before implementation. After implementation capture actual before/after screenshots, interaction recordings where motion matters, and device/accessibility/performance evidence. Report untested physical devices honestly. Require separate visual sign-off; green tests alone do not qualify. Do not merge or deploy without the applicable authority. No new canonical skill is created by this standard.


## 8. Global AIQ Hair Ecosystem — market parity, human-first innovation and evidence
**Added:** 2026-12-13 · Proposed shared support-standard update for review; not a new canonical skill or competitor-driven implementation backlog. Applies across HairPlan.PRO, HairPlan Me (app.hairplan.eu) and Lead Radar when adopted by each product. Product-local rules, safety, tenant/user boundaries, owner-approved visual identities and release gates stay authoritative.

### Purpose and value rule

Build for the real people who work behind the chair, sit in the chair, or advise the business — not for an AI demo or a developer dashboard. Product standards should protect the ability to compete on essential jobs while making them easier to understand, more efficient, more beautiful and more useful. Do not let HairPlan be rejected because a meaningful, evidenced user job is missing; solve it by improving an existing flow, connecting an authorized service, or — only when justified — a bounded new capability. "Competitor has feature" is not proof of customer demand. "We are different" is not a reason to permanently ignore a proven user need.

The common direction is **listen → observe → understand → benchmark → propose → verify → learn**. Design at eye level: a barber, stylist, owner, apprentice, consumer or consultant should recognize their own situation and know the next action without needing to learn technical vocabulary. Preserve individual agency: recommendations are explainable, professional choices remain with the stylist, human and policy gates remain intact.

### A. Three products, three distinct user experiences

| Product and person | Core job | Case to validate (hypothesis, not user feedback) | Product boundary |
|---|---|---|---|
| HairPlan.PRO · independent stylist/barber | Deliver the right treatment, remember the result, keep hands free and avoid mistakes | Returning color client; barber consult on style and scalp/haircare; a chair renter recommends an appropriate product using their actual stock | Professional case, sources, salon-tenant data, Smart Mix, controlled connectors; not a second booking system or POS |
| HairPlan.PRO · colorist / owner / team / apprentice | Guided decision support, product usage, training, client relationship and sustainable salon economics | Root regrowth + previously treated lengths; formula/version and actual measured grams; manager reviews real consumption and quiet hours; apprentice learns why before acting | Domain engine decides safety/formula constraints; Guardian and stylist approval; authorized stock, client and owner context only |
| HairPlan Me · consumer | Understand own hair, choose a practical routine, communicate with a stylist, follow progress | New resident has curly hair and seeks an appropriate stylist; customer saves a look before appointment; product scan, understandable recommendation and subsequent check-in | Consumer profile and consent; cosmetic guidance not medical diagnosis; share only selected authorized content to professional and respect expiry/revocation. Do not assume consumer repo shares the PRO backend |
| Lead Radar · AIQ consultant / sales operator | Understand a local market, find the right salon/barber, prepare a helpful consultation and show a documented growth opportunity | Compare selected neighborhoods, locate a publicly stated brand/vegan salon, voice-filter the map, prepare a marketing audit and follow-up draft | Public evidence plus operator-private CRM; no access to salon client records or private-person financial data. Separate Maximus from Kylie and private assistants |

Cross-product journey (target, not claim of live integration): Lead Radar finds a salon's documented market opportunity → a human consults and the salon authorizes a HairPlan.PRO connection → HairPlan.PRO supports the professional treatment and salon growth → the consumer may opt into HairPlan Me / share a look / HairPass where available → authorized outcome or follow-up in each product. Across the bridge transfer only required purpose-bound, validated data; do not create one universal memory, one unrestricted token, a shared private customer store or automatic cross-product access.

**Repository provenance:** Before work locate exact current checkout, origin, environment and release SHA for each product. HairPlanPro and lead-radar are separate repos. The historical 2026-09-23 HairPlan Me audit in HairPlanPro (`docs/audits/source_of_truth_discovery/HAIRPLAN_ME_AUDIT.md`) describes a local candidate and Cloudflare consumer runtime, not a verified current GitHub source/deployment. Revalidate consumer provenance and its own rules before implementation. Do not infer that app.hairplan.eu belongs to a different repo simply by name. No cross-repo code writes from one product's worktree.

### B. Real user research gate: ask, don't invent

Recruit a small, consent-based salon/barber/consumer pilot appropriate to the task. Suggested initial discovery cohort, subject to owner approval: an independent barber, a solo stylist/chair renter, a busy colorist, a salon manager with staff, an apprentice and haircare consumers with differing needs. Include accessible language/device needs and varied hair types without demographic stereotyping. This cohort is qualitative, not statistically representative. Do not fabricate interviews, quotes, testimonials, salon counts or completion data. An AI-generated persona, demo or scenario is a hypothesis until a user validates it.

Ask in everyday language, without selling the solution first:
- What do you do before, during and after a visit? Show us your real steps and the tools you actually open.
- Where do you wait, repeat a task, get interrupted, switch applications or lose important information?
- When do you need both hands? Which actions should work with voice, and which must you see or confirm manually?
- Which product brands, tools or booking systems do you want to keep?
- What is difficult to understand, or feels too technical? What information helps you trust an answer?
- What never must the AI decide on your behalf? When should it ask or hand off?
- What do you wish the system remembered? What should it explicitly not retain?
- Which improvement would save real time or help the client today? Would you choose/use/pay for the completed outcome? Do not fix prices or make revenue promises from hypothetical feedback.

Observe work instead of collecting unnecessary client data. Consent for photos, video, voice and usability observations is separate from any data-training permission. Use synthetic/demo cases or suitable anonymized data where feasible, and authorized environments without exposing customer names, faces, salon finances or private records. Keep source notes and research records in the correct product/user/tenant scope. Never move salon or consumer data into Lead Radar's public research layer.

Capture one case with: role, context, urgent task, existing workflow, tools/brand, desired outcome in user words, actual pain, workaround, constraints, consent/authorization, source type, date, observed vs assumed, smallest proposed change, and validation plan. No user claim without evidence. A repeated real problem or a critical safety blocker can justify priority; a beautiful mockup alone cannot.

### C. Competitive parity and opportunity matrix (one shared method, product-owned evidence)

Use each target product's existing competitor dossiers/capability matrix/coverage ledger. In HairPlanPRO follow CONSTITUTION.md §2 and `docs/competitors/README.md`; in Lead Radar follow its existing master build prompt and connector/UX ledger; in HairPlan Me discover the authoritative equivalents first. Do not create duplicated ledgers or a competing design system.

A proposed benchmark row includes: product, target role, salon/consumer/consultant case, user job, need evidence, competitor and platform, dated official source/actual screen or authorized test recording, public claim vs direct interactive observation, existing internal route/component/API, verified capability status, task completion/time/taps/errors and understanding, accessibility/device, brand/region/entitlement scope, privacy/security/cost, priority, next smallest experiment, acceptance/evidence/owner. Status stays VERIFIED / PARTIAL / MISSING / UNKNOWN / LEGACY / DO NOT REBUILD (or the product's canonical more specific state).

Label response as:
- **MATCH:** a material user job needs parity, preferably by reusing and connecting current functionality.
- **BEAT:** a high-value journey has a measurable opportunity for fewer steps, fewer mistakes, clearer reasoning, safer outcome, better response time or better comprehension.
- **INTEGRATE:** another good specialized product owns the authoritative job (booking/POS/telephony/catalog). Verify official API, rights, actual connection, cost and fallback; no unauthorized embedding or data bypass.
- **GAP:** a real need is not fulfilled by the current product; evidence, impact and smallest possible implementation go into the approved roadmap.
- **LATER / REJECT:** optional or low-value / unsuitable and unsafe work; state reason, alternative, revisit trigger. This is not a blanket exclusion of essential jobs.

Study the workflow, not just screenshots: same task, same scenario, region and device, time to useful outcome, taps, corrections, context switching, error recovery, confidence and real user feedback. Compare compatible offerings; public marketing does not verify live availability, real response time or booking success. "Not seen" is not "does not exist." Prefer authorized account/test, public demo/help, a dated screenshot and a real journey. Use the competitor's own source; never clone UI, proprietary models, assets, code or restricted manuals. No undisclosed monitoring, credential sharing or reverse engineering of closed systems.

Keeping up: propose one lightweight recurring review of new product/technology signals, documented in the existing radar/dossiers, with one actionable verified insight at a time. Proposed cadence weekly market scan + periodic real-user case review (operational cadence requires owner approval; no new external automation or paid API on this instruction). Re-validate at major version/terms changes; retain dates and mark stale sources. Only user-critical blockers and high-value validated gaps become build items after approval. No demand to match all superficial functionality simultaneously.

Seed reference categories (research candidates, not claims of latest actual capability):
- Producer assistants, consultation and learning: L'Oréal Stylist Companion / My Hair iD, Schwarzkopf House of Color, Wella Digital Shade Chart/Navicare, Kérastase K-Scan; compare multi-brand source authority, diagnosis, why/explanation and follow-through.
- Professional mixing/economy: Vish, POUR, SalonScale, Color Coach, Blendsor and relevant newer market participants; compare from case to actual measured grams, inventory, saved formula, waste and fallback.
- CRM, booking, communication/voice: Meevo Convobar & MeevoIQ, Phorest Front Desk AI, Fresha AI Concierge, GlossGenius, Planway/Hairtools and locally used booking providers; compare actual availability, work handoff, user approval, return from external system and false-success behavior. Integrate where possible; not mandate parallel CRM/POS.
- Consumer haircare: research lawful/public user journeys for guided photo/scan, personal routine, virtual look, clarity, product comparison, progress, opt-in sharing and booking handoff. Benchmark what people can actually do, not a cosmetic/medical effectiveness claim.
- Lead research and advisory: compare local lead discovery, real data provenance, map filtering, AI/SEO visibility, customer intent, useful private pitch/website demo and actionable report. No fake rankings, fabricated financial data or promises.

Official source starters for producer/CRM and mixing research (revalidate, use product-local dossiers with dates): https://uk.lorealaccess.com/stylist-companion · https://www.lorealprofessionnel.com/all-products/hair-color/virtual-try-on · https://www.schwarzkopf-professional.com/com/en/inspiration-education/education/the-house-of-color.html · https://education.wella.com/course/view.php?id=12071 · https://www.kerastase.com/kscan · https://getvish.com/color-bar-guide/ · https://www.salonscale.com/features · https://www.meevo.com/features/convobar · https://www.meevo.com/meevoiq · https://www.fresha.com/en-GB/for-business/features/ai-concierge · https://www.phorest.com/gb/features/ai-features/. These are public first-party descriptions, not independent live tests or permission to reproduce assets/contents.

### D. Human-first visual and agent interaction: creative, but functional

Use the user's words and context to design the next action. Product-specific visual identity remains intact; do not force Lead Radar, HairPlan.PRO and HairPlan Me into an identical theme/template. In PRO the craft is the hero: quiet premium Black/Ivory where supported, salon/tablet context, readable live numbers, precise colour/pigment relationships, one action in the chair, no tiny technical clutter. In Me, a consumer's own hair, goals and progress are the hero: approachable camera/photo guidance, simple routine, comparisons and opt-in sharing; never judge appearance or fabricate outcome images. In Lead Radar the map and evidence are the hero: matched icons and labels, useful filter/layer/legend, clear provenance, field-sales mobile and contextual desktop split-pane. Use licensed/authorized photographs or original generated visuals with honest labeling where necessary. No cloned competitor screens, decorative numbering, neon, random gradients or aesthetic churn.

For each screen ask: What does this mean to the user? What choice does it enable? Is it the most relevant next action? What is the actual data and status? Can the user recover? If a widget has no purpose, remove or defer it. Teach with plain Danish or the selected supported locale, visual state and optional deeper explanation. Localize real terminology, number/currency/unit formatting, service category, region and booking/provider coverage; do not assume all countries share the same manufacturer catalog or claims. Use one purposeful hierarchy, consistent icons and existing tokens, responsive layout plus accessibility.

For voice-first UI: handsfree where appropriate (not unsafe while driving), explicit microphone control, visible listen/work/speak/mute/stop, turn-by-turn action receipts, manual fallback and no unstable focus/oscillating widgets. Agents receive typed, authorized tools bound to current user/tenant/case and view. Do not expose unrestricted computer/browser/database or other salon's data. Motion should show actual focus, explanation, progress or confirmed action. Synchronize only from real events, respect reduced motion, touch, keyboard and interruptions. Never hide safety/measurements or override professional decisions for convenience.

### E. Brand-independent architecture and model evaluation — not indiscriminate training

HairPlan's ambition is compatible support of multiple brands, not an assertion that every brand is supported today. Genbrug eksisterende brand adapters, product catalogs, manufacturer-claim registry, allowed uses, approval/version/provenance and deterministic safety/chemistry rules. Enabling another brand must not delete inventory, formulas or journal history. Add a brand by validated documentation and market/series-specific data, approved source rights, claim-level verification, cross-brand comparison tests and explicit unsupported/unknown states. Do not copy proprietary formulas or manuals into a shared dataset or equate shade codes between brands. Never present incompatible products or invented formulas as safe.

Use open interfaces / model-neutral tool contracts when supported; "open source/open weight" is a potential model/infrastructure strategy, not permission to expose AIQ intellectual property, brand manuals, private data or all credentials. No release/license changes by implication. Evaluate candidate models on task-specific examples, quality, latency, cost, safety, vision/voice/tool support, governance and hosting feasibility. Prompt/context + retrieval of approved knowledge + structured tools + deterministic rules + evals before fine-tuning. Use authorized, synthetic or otherwise permitted examples only; do not fine-tune from competitors' content, private salon/customer/Workspace data or inferred preferences. No paid training/hosting or provider migration without explicit approval.

### F. Measurable quality, creative experiments and step-gates

For each high-value user case set baseline and a realistic proposed improvement before building (not a claim of achieved effect):
- completion without external help; time to useful outcome; taps/interaction count; error frequency/recovery; what the user understood; user confidence/feedback; safety/data correct; performance/latency; actual per-task API cost.
- PRO: completed documented treatments, context/case continuity, plan vs measured gram accuracy, manual/voice fallback, source and stylist confirmation; barber/independent workflows must make sense without forcing a color-only treatment.
- Me: comprehension and completion of personal routine, progress/check-in, photo or scan, correct consent/share/withdraw, no unverified health claim or beauty judgment; no manipulative streaks or engagement targets.
- Lead Radar: time from area/lead to documented useful brief/approved demo, lead qualification, CRM truth persisted after reload, follow-up drafts, actual measured outcomes, no generated monetary ROI without source.
- Customer research: compare before/after on the SAME case, devices and task inputs, with actual feedback. Targets are chosen after baseline; qualitative pilot learning is not statistical proof.

Sequence for any meaningful improvement: 1) read product rules and existing coverage; 2) observe current flow and user evidence; 3) compare one relevant competitor task and decide MATCH/BEAT/INTEGRATE/GAP/LATER; 4) present a small visual proposal with clear value and approval, where substantial UI; 5) implement one bounded change, preserving canonical data/tool contracts; 6) run targeted + required gates and show before/after, light/dark where supported, 390/820/1440 plus product device matrix, real touch/voice/keyboard where applicable, reload, focus, safe areas, no unintended overlaps, loading/error/empty/offline/retry/revoke, cost and safety; 7) separate design approval and real-user feedback, update existing ledger, stop before next package. No security or data-truth compromises for visual work, no merge/deploy without approved scope. Distinguish documented, coded, locally/lab tested, visually verified, live verified, approved and deployed.

Each product's builder reports: what existing task was improved, exactly why, evidence/source/date, actual user case or hypothesis, benchmark task, owner/branch/SHA, smallest fix, before/after and test status, unresolved gaps and next decision. Keep a portable shared research methodology, but product-specific case/data and recorded evidence stay in their rightful repos/tenants. The product owners must explicitly adopt this support-standard update; draft global PR alone is not runtime adoption.

**Global founder rule:** We improve until people in real salons, barbershops, at home and in field-sales work can say "det giver mening, og det hjælper mig". We do not measure progress by how many features, agents, tabs, models, animations or lines of code we added.