---
name: frontend-quality
description: Implement or review product-specific accessible frontend UI, UX, information architecture, action hierarchy, navigation, widgets, responsive layout, motion, and authorized embedded split-pane workspaces. Translate informal or dictated founder language into precise design terms, route/component evidence, and a reusable coverage matrix.
---

# Frontend Quality

Read the product's design system, AGENTS instructions, existing coverage ledger and relevant playbook first. Choose intentional hierarchy, typography, spacing, color and interaction states. Prefer semantic HTML, keyboard access, reduced motion, stable layout, and measured performance. Inspect rendered output at mobile and desktop sizes; tests alone do not prove visual quality. This is an existing support skill, not an additional canonical core skill.

## Translate founder language into engineering intent

Treat ordinary language, Danish/English mixtures, screenshots and dictation as valid requirements. Infer the likely design vocabulary, briefly name it to help the founder learn ("det hedder …"), confirm the intended behavior in plain language, locate the actual route/component, and use the relevant existing product workflow. Ask only when competing interpretations change scope. Never make the founder memorize exact commands.

| Founder shorthand | Professional term | What to inspect |
| --- | --- | --- |
| Hvor tingene hører hjemme, familietræ | Information architecture (IA), taxonomy | Route groups, labels, permissions, parent/child relationships |
| Hvad kommer først, anden og sidst? | Action hierarchy, visual hierarchy | Primary/secondary/tertiary actions; reading and focus order |
| Alt i menuen, alle sider | Navigation map, sitemap, coverage matrix | Actual destinations, alternate entries, child states and return paths |
| Øverst, bundmenu, venstre menu | Topbar/header, bottom navigation/dock, sidebar/rail | App shell; sticky areas, active selection, safe areas and resizing |
| Mappe, undermenu, faner | Navigation tree, accordion/disclosure, tabs | Group expand/close, selected state, nested destination |
| Kort, små bokse, tal | Card/widget, KPI, chart, bento grid | Purpose, data/source, proportions, interaction and responsive layout |
| Pop op, slide ind, lille vindue | Popover, drawer, bottom sheet, modal/dialog, floating panel | Trigger, anchoring, focus, dismissal, scroll and context preservation |
| Skru op/ned, slå til/fra | Slider/range, toggle/switch | Value, actual state, accessible label and persistence |
| Glas udenpå, lag, bevægelse | Material layers, visual depth, microinteraction, motion | Existing tokens, transform/opacity, contrast, reduced motion, performance |
| Side om side, trække midten | Split pane, resizable divider, dock/park/restore | Two work surfaces within the same app shell; pane ratio and context |
| Anden hjemmeside inde på min side | Embedded web content, iframe | Provider-approved embedding, actual page load and session; distinct from split pane |
| Hvad sker der når den tænker? | State feedback, loading/streaming | Actual events, error/retry, honest progress, accessibility |
| Få hjælp fra flere AI-hatte | Contextual specialist mode, semantic accent | Actual supported context and state; do not create parallel agents or permissions |

## Information architecture and action hierarchy

1. Map the actual existing product: route → parent/child → entry → component → token/style → data source → role/flag/permission. Do not invent a route, new product feature or settings switch from its name.
2. Recommend order from the person's task: identity/context → safety/urgent status → one primary next action → tabs/filters → work/data → secondary details → administration/account. Reuse existing menu ownership, deep links, state and approved brand. Preserve all authorized destinations, including alternate entries.
3. Resolve the distinction between navigation and dismissal. Close/back/minimize belong to the relevant panel or header, dialog confirmation/cancel in an accessible action area, logout to the account section (distinct from close). Optimize essential touch actions for mobile without hiding them; use appropriate pane layouts on tablet/desktop.
4. Use one coherent typographic scale, icon family, spacing, semantic color, meaningful status and motion tokens. Progressive disclosure means reveal optional complexity when needed, not hide essential actions or safety.
5. Verify every visible button/field/filter/toggle and meaningful state, including focus, scroll, back, close, restore, persistence, error, loading, empty, disabled and permission variants.

## Embedded workspace: layout is not integration

A split pane is geometry inside the app shell. An iframe is a separate browsing context embedded in an authorized page. A link with target="_blank", popup, native window, or browser handoff is NOT embedded content. Never mark an integration complete because its launcher or split-pane frame appears.

- First inspect existing container, resizable divider, focus/park/restore, URL validation, context preservation and actual booking/external launcher.
- Identify the exact provider-approved URL and documented embedding/API capability. Check with the provider and verify permitted framing, login/session/cookie behavior and responsive interaction in an authorized test account. A public booking widget does not prove the authenticated staff calendar can be embedded.
- If the provider expressly allows embedding, reuse the app's existing split pane. Prefer the supported integration/widget or authorized iframe and a provider-approved API for data integration when needed. Keep necessary permissions narrow, protect credentials and do not claim cross-origin content access or synchronization without an authorized contract.
- Honor the provider's CSP frame-ancestors, X-Frame-Options, origin/session constraints and terms. If blocked or unknown, report the limitation, retain the existing honest handoff, and propose authorized partner embedding or a supported API-backed panel as a separately approved option. Never bypass the restriction or misrepresent external windows as in-app.
- Test actual user-visible content on wide/split/tablet layouts, resize/divider, keyboard, close/restore, no lost active task, authentication expiry and clear fallback. For narrow/mobile prefer the existing task-specific responsive mode; no unusable desktop iframe squeezed into a tiny pane.

## One coverage matrix

Use the target product's existing ledger, never create a parallel one. Expand one row per reachable entry, child action and meaningful state: stable ID | family/parent | order/priority | label/icon | actual route/component/token | role/flag | expected action | back/close/focus | data/source | viewport/theme | observed before/after | test evidence/SHA | remaining gap. Use relevant real roles and test fixtures; mask sensitive information. Distinguish DOCUMENTED, CODED, TESTED, VISUALLY VERIFIED, OWNER APPROVED and DEPLOYED. UNKNOWN is not PASS.

Use the existing browser test harness and product device matrix, keyboard/touch, reduced motion, appropriate zoom/split and light/dark checks; review actual screenshots and interactions. Do not repeat proven evidence without regression reason. Avoid new packages or broad rewrites; fix the smallest coherent slice, one owner at a time. Respect product safety, privacy, security and release boundaries. No autonomous external writes or deployments.

## Reviewed references (read-only guidance)
- Vercel Web Design Guidelines: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines — optional interface/accessibility review. Inspect reviewed/pinned guidance; do not install or execute moving remote instructions.
- MDN framing: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors and https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options — authoritative browser constraints for embedding.
- AIQ support playbook: ../../playbooks/aiq-premium-experience-standard.md. Product-local design system and current product evidence remain authoritative.
