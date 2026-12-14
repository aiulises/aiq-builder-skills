---
name: pwa-mobile
description: Develop PWA and mobile browser behavior.
---

# Pwa Mobile

Audit installation, cache, service worker scope, update path, offline states and permission UX. Test on target devices. Avoid serving stale bundles after release and verify navigation from a clean install and an existing install.

## Web-to-store readiness (reuse first)

Read [mobile distribution memory](MEMORY.md) when a web/PWA product is proposed for iOS or Android stores. Audit whether a native shell already exists; do not create a second frontend or duplicate the backend. Consider Capacitor only after identifying device-specific value and proving the web workflows. A packaged website is not a guarantee of store acceptance. Use `apple-release-gate` for iOS and the current Google Play policies for Android. Document the actual native integration, physical device evidence, release signing, privacy and billing model before recommending submission. Do not install dependencies, sign builds, enroll in paid developer programs or submit to stores without separate approval.

## Try-first distribution and QR/NFC entry

Read [M-002 in mobile distribution memory](MEMORY.md) before proposing App Clips, public QR/NFC entry, mini demos or install-free onboarding. Prove the smallest useful, accessible browser flow on both iOS and Android first. Prefer one canonical public context URL with browser fallback and reuse existing secure enrollment/link resolvers; never encode a private customer token in a permanent public QR/NFC tag. An iOS App Clip is an optional native target of a corresponding full iOS app, not a feature unlocked by a PWA or Capacitor alone. Existing Apple release, product approval, tenant isolation, consent and billing gates apply. Do not introduce a separate app, auth/database or paid service merely to obtain an App Clip. Treat install conversion as secondary to successfully completing the user's task.
