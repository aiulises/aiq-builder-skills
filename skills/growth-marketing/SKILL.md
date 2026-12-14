---
name: growth-marketing
version: 1.0.0
owner: global-aiq
purpose: Acquisition funnels, 5-second landing page clarity, onboarding aha-moments, and retention loops.
---

# Growth & Marketing

## WHEN TO USE
- When designing landing page layouts, value propositions, hero sections, and CTA placement.
- When creating user signup flows, onboarding questionnaires, or re-engagement email triggers.

## WHEN NOT TO USE
- When executing raw database migrations or server clustering.

## REQUIRED INPUTS
- Target persona definition.
- Primary value proposition statement.
- Landing page copy and hero imagery.
- Funnel milestone definitions.

## PROCESS: THE 7-STAGE GROWTH ENGINE
1. **Acquisition:** Identify traffic origin (organic SEO, direct outreach, social proof).
2. **Landing Page Conversion:**
   - `[AIQ RULE]` Enforce the 5-Second Rule: A new visitor must comprehend the product, audience, and core benefit within 5 seconds.
   - Clean hero section with single primary high-contrast CTA (hitbox height ≥ 52px).
3. **Zero-Friction Signup:**
   - `[AIQ RULE]` Never ask for phone number, address, or credit card before proving initial value. Offer 1-click Google/Apple login or magic link.
4. **Onboarding & "Aha Moment":**
   - `[HEURISTIC]` Guide user to their first high-value result in ≤ 90 seconds (e.g. first instant formula or scan).
5. **Contextual Paywall:** Trigger paid upgrade modal at the exact moment of highest perceived value.
6. **Retention Loop:** Event-driven re-engagement (e.g. "Client toner touch-up due in 3 days").
7. **Referral Incentive:** In-app word-of-mouth loop ("Invite a salon colleague, get 1 month free").

## STRUCTURED OUTPUT
```text
GROWTH FUNNEL AUDIT:
  Landing Page Clarity: PASS (5-second test satisfied)
  Signup Friction: Minimal (1-click Google/Apple auth)
  Time-to-First-Value: 75 seconds (PASS)
  Paywall Timing: Contextual on formula unlock
  Referral Hook: Configured
```

## FAILURE CONDITIONS & HEURISTIC INVARIANTS
- `[AIQ RULE] [FAIL]` Landing page contains multiple competing primary CTAs with different goals.
- `[AIQ RULE] [FAIL]` Requiring a credit card before a user can see any sample analysis or basic value.
- `[HEURISTIC] [WARNING ONLY]` Time-to-first-value is 110s instead of 90s. **(Heuristics do not block release).**

## APPROVAL LEVEL
- **YELLOW**: Significant funnel or landing page copy rewrites require growth lead review.

## VERIFICATION
- Test script: `bun test test/growth_events.test.ts` verifying all funnel stage event emissions in DOM.

## DEPENDENCIES
- `universal-event-contract` (for funnel telemetry).
- `pricing-offer-arch` (for landing page pricing tables).

## SOURCE REFERENCES
- `SRC-POSTHOG-EVT`: [PostHog Event Tracking](https://posthog.com/docs/libraries/node)
- `SRC-W3C-CWV`: [web.dev Performance Impact](https://web.dev/articles/vitals)

## LAST VALIDATED & REVALIDATION TRIGGER
- **Last Validated:** 2026-09-23
- **Revalidation Trigger:** Quarterly growth review.

## Trust-first conversion & visual design memory
For landing, onboarding, form, proof, public presentation and post-submit flow reviews, read [Premium Design Memory D-008](../premium-product-gate/MEMORY.md) and the [premium-product-gate](../premium-product-gate/SKILL.md). Use the five-part comparison (headline, form, credible proof, decision hierarchy, truthful post-submit outcome) as testable design hypotheses. Existing funnel metrics and milestones remain authoritative; do not invent conversion lift. Contextual offers, referrals and retention must remain transparent, voluntary and product-authorized: show applicable totals/terms before commitment, distinguish receipt from confirmed booking/response, preserve access to privacy, support, exit/cancellation, and never use false urgency, fake social proof, concealed prices, obstructive flows or preselected marketing consent. Significant changes and external actions remain approval-gated. Use existing product-owned coverage/telemetry rather than parallel tracking.


## Helpful retention and permissioned timing
Read [MEMORY.md](MEMORY.md) R-001–R-004 before proposing notifications, habit loops, re-engagement, churn/retention analysis or personal reminders. Optimize meaningful completed tasks and voluntary return, not screen time, compulsive streaks or app-open probability. Prefer already authorized user-selected goals, explicit timing preferences and actual business/service events. Distinguish service, education and commercial communication; enforce existing channel permissions, consent, opt-out, Guardian/approval policy, cooldowns and quiet hours. No covert Wi-Fi/device fingerprinting, inferred home/location, device-ringer/notification-settings surveillance, private contacts or vulnerability scoring. Do not add tracking or external sending from this skill alone. Analytics and permitted operational data have separate purposes, authorities and scopes. Pilot one low-risk first-party use case and measure benefit and burden honestly before expansion.


For personalized feeds, chronological histories, relationship suggestions and commercial discovery, also read [MEMORY.md](MEMORY.md) R-005. Optimize relevant, bounded task completion with transparent sorting and a clear end, not ad exposure or endless attention. Do not mine private communications, hidden social affinity, individual ad-value scores or inferred emotional relationships. User-controlled grouping, permissioned business facts, meaningful outcomes and visible source/recency take precedence over opaque engagement ranking.

## Organic product discovery and AI search
Read [MEMORY.md](MEMORY.md) R-006 before launch directories, comparison pages, SEO/AEO/GEO or product listing work. Treat relevant independent directories and searchable first-party product documentation as discovery candidates, not guaranteed free users or AI recommendations. Audit public product truth, launch eligibility, ranking/comparison relevance, listing terms and owner approval. Make useful, evidence-backed pages for actual buyers; no mass submission, fake reviews, fabricated comparison, automated account registration or backlink schemes. Prepare a reusable listing brief, prioritize a small number of qualified channels, and measure acquired qualified visits and activated users without inventing attribution. Separate organic, sponsored and editorial placements. Follow each site's rules; external submissions and paid listings require separate approval.
