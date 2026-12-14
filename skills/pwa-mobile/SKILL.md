---
name: pwa-mobile
description: Develop PWA and mobile browser behavior.
---

# Pwa Mobile

Audit installation, cache, service worker scope, update path, offline states and permission UX. Test on target devices. Avoid serving stale bundles after release and verify navigation from a clean install and an existing install.

## Web-to-store readiness (reuse first)

Read [mobile distribution memory](MEMORY.md) when a web/PWA product is proposed for iOS or Android stores. Audit whether a native shell already exists; do not create a second frontend or duplicate the backend. Consider Capacitor only after identifying device-specific value and proving the web workflows. A packaged website is not a guarantee of store acceptance. Use `apple-release-gate` for iOS and the current Google Play policies for Android. Document the actual native integration, physical device evidence, release signing, privacy and billing model before recommending submission. Do not install dependencies, sign builds, enroll in paid developer programs or submit to stores without separate approval.
