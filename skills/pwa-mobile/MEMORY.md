# Mobile distribution memory

## M-001 — One web product, optional native distribution (2026-12-14)

**Reference intake:** Founder-supplied short video about publishing web apps in Apple App Store and Google Play, mentioning Capacitor/Cordova and payment handling. Extract the architectural principle; not the creator's code, branding or promise of approval.

**Verified sources:** [Capacitor installation](https://capacitorjs.com/docs/getting-started) supports adding the runtime to an existing web build. [Apple review guidelines](https://developer.apple.com/app-store/review/guidelines/) §4.2 require value beyond a repackaged website; §2.1 requires a complete reviewable app. [Google Play functionality policy](https://support.google.com/googleplay/android-developer/answer/9898783) requires adequate mobile utility. [Google Play payments policy](https://support.google.com/googleplay/android-developer/answer/9858738) and Apple §§3.1.1/3.1.3 constrain digital billing, subject to current exceptions and regional terms. Recheck primary sources immediately before submission. No video vendor or one-prompt publishing service has been evaluated.

**Reusable decision:** Compare PWA-only vs a thin native shell with meaningful device integration vs fully native. Keep the existing shared UI, authenticated API and domain rules; use platform adapters only where they add measured value. Audit existing repository, installability, camera/QR and hardware/voice suitability before choosing Capacitor. No duplicate database, login, booking or billing system. Never promise approval or use a wrapper to bypass store rules.

**HairPlan application hypotheses (not implemented or device-verified):** 
- PRO: test whether native camera/QR and reliable, acknowledged treatment control-time alerts materially improve hands-busy salon work. Bluetooth-scale integration requires separate hardware/plugin proof; voice/microphone background behavior requires physical tests, explicit permission, visible controls and privacy review. Never infer that treatment is complete or safe to rinse from a timer.
- Me: test better camera capture, contextual links back to consultation and consent-controlled notifications. Keep HairPass in the existing wallet flow where possible; a store app is not required merely to distribute a pass.
- Lead Radar: retain its web workspace unless a measurable field-sales mobile need justifies packaging. Do not package all products merely for store presence.

**Acceptance evidence:** existing repo inventory; approved business case; signed staging native build on actual iOS and Android devices; safe areas, keyboard, back, deep links, offline/resume and update path; auth and tenant isolation; camera/microphone/Bluetooth permissions including denial and revocation; notification delivery limitations and manual fallback; privacy/data safety declarations and account deletion; product-specific billing classification and server-side entitlements; reviewer demo; accessibility, performance and store metadata. TestFlight / Play internal testing precede production submission. A successful build is not a successful review.

**Payment boundary:** Separate digital subscription/feature access from payments for salon visits and physical products. Confirm the exact business model and applicable storefront policy before enabling Stripe, StoreKit, Play Billing or links. No assumption that salon B2B subscriptions qualify for an exception; keep current conservative release gates until reviewed.

**Status:** RESEARCH / DEFERRED. Documentation only; no package installation, developer account spend, app build, submission or runtime changes. Prioritize working salon/consumer flows and pilot validation first. Founder approval required before a separate native packaging experiment.
