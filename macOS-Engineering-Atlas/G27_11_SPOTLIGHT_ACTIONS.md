# G27-11 — Spotlight, Apps, clipboard and actions

Target 27.2.1 / 26B131; partial documentary scope, no reference runtime. Direct 27-family Apple overview and actions guides inspected. Detailed clipboard history, Apps and keyboard guide retrieval limited by 429; no inferred retention, default enablement or exhaustive shortcut set. See g27-11.* in SOURCES.json. GNOME/GIO/GDK documentation is API evidence only; Wayland Explorer is a secondary XML-derived reference. Its compositor matrix lists Mutter 51 without ext-data-control-v1; actual installed version and privileges require probe. Do not bypass unavailable permissions.

## Surface and state model

Independent launcher candidate: closed -> open/query -> results or empty/loading/error -> selected result -> preview or action form -> explicit invocation -> pending/outcome -> close or return. Keep query, cursor, IME composition, scope, selection ID, provider request generation, preview and argument state separate. Position/size persistence is per user/output candidate; reference geometry, material, timing, ranking, default layout and fullscreen behavior remain unmeasured. Use G27-04/06/07 for capture and controls. Apple guide documents query navigation, location reveal with Command, arithmetic/conversions/definitions, clipboard search and result actions. Action browsing uses Command-3; Escape backs out of an action form. The guide describes Return execution after filling fields; for the Linux candidate require an additional explicit confirmation for consequential operations. This is an intentional safety difference, not a Mac observation.

## Search providers and app launcher

Use bounded asynchronous providers: app registry, permitted files, settings, typed utilities, optional cooperating personal-data providers. Each request carries generation, provider ID, scope and authorization epoch; cancel superseded work and ignore stale responses. Provider errors and unavailable results do not masquerade as an empty complete index. Check access before dispatch AND before exposing metadata. Preserve result identity and focus on updates; never autoactivate the top result when ranking changes. Ranking is an independent candidate combining match quality, explicit scope and opt-in local usage; no Apple weights are asserted.

GNOME SearchProvider2 supports initial/refined search, metadata, activation and launching full search. Respect user inclusion/order and service lifecycle. Use as one adapter, not as a claim of parity: native overview grouping and generic activation do not provide a full argument/action surface. Never forward clipboard contents or excluded personal data to arbitrary providers. Enforce per-provider query scope and bounded result count. GIO registered apps need visibility filtering; launch accepted is not startup ready. Stable desktop IDs, authorized activation context and typed URI/file inputs; no construction of executable commands from search text. Distinguish cold launch, activation of running app, window selection and readiness. Fn-Shift-A is documented in rolling Apple shortcut support; Linux mapping conditional on actual hardware.

## Actions and quick keys

[Capability catalog](23_DESIGN_TOKENS/g27-search-capabilities.json): 25 candidate capabilities, unbound and OPEN. Each action has stable ID, typed inputs, required permission, available adapters, effect classification, confirmation policy, target identity and cancellation semantics. Quick keys map aliases to registered actions; parse arguments according to schema, reject collisions, display the effective target and required fields, and allow editing/removal. Suggested key assignment after first use is documented; candidate records user consent and avoids overwriting an existing alias. Never execute from matching text alone. Revalidate authorization and target revision before dispatch; bind confirmation to exact action and arguments. One request ID per invocation; asynchronous completion cannot invoke a second action. Read-only calculation uses restricted parser, not eval or shell execution. Currency rates carry source timestamp and offline/stale status. No claim of identical provider catalog or Apple ranking.

## Clipboard history

Documented scope: searchable previous text/files. Other history controls, retention, limits and exact behavior remain UNKNOWN pending direct guide or capture. Separate current selection, primary selection, historical entry and drag data. Candidate history disabled by default; opt-in, local bounded memory, explicit retention, clear history, source exclusions where reliable, no logging or cloud sync by default. Do not claim perfect secret detection: exclude sensitive/unknown source when policy requires; disable capture on lock and protected context, never expose data to AI without explicit item consent. File references are not file copies; revalidate permission and existence on reuse. Cancel pending reads on offer replacement, owner loss, lock, disable or generation mismatch. MIME preferences, bounded byte/time budgets and parser isolation. GDK clipboard async reads do not grant background/global capture. Privileged Wayland data-control requires compositor support and authorization. If no supported authorized manager route, expose explicit user-initiated clipboard interaction only; no privileged injection or workaround. Clear history revokes pending reads and cached previews.

## Optional AI

Apple 27 guide describes Siri AI beta and Apple Intelligence restrictions; language, device, regional availability and quotas vary. Existing g27.siri-search and g27.excluded-apps remain separate evidence. Local search must remain functional with AI disabled, offline or model failure. Independent assistant adapter consumes only selected authorized context, with no automatic access to screen, clipboard, account, personal index or actions. User sees proposed effect; use same typed action/permission gate as non-AI. Local model integration optional, no resident model loaded at idle by default; benchmark memory and startup on actual machine. Apple-specific services unavailable unless lawful supported integration exists.

## Reference fixtures (not executed)

P01–P04: open, close, reposition, resize, focus restore and fullscreen/output variants.
P05–P08: app/file/settings search, provider order/exclusion, empty/error and stale asynchronous query.
P09–P12: selection retention during rerank, file location reveal, Quick Look, app launch accepted vs ready.
P13–P16: calculation, invalid expression, unit and stale currency conversion.
P17–P20: action filter, argument editing, Escape return, quick-key assignment/edit/collision.
P21–P24: permission denied, changed target, confirmation bound to arguments, duplicate completion.
P25–P28: clipboard opt-in, multiple MIME formats, replaced offer, lock/clear during pending read.
P29–P32: unavailable compositor capability, excluded/sensitive source, missing file reference, bounded history.
P33–P36: AI disabled/offline, consent revoked, model error, consequential action proposal.
P37–P40: Arabic/English and IME, accessibility focus, high-load search and idle memory/wakeups.

Capture actual reference and Linux traces, query-to-first-result, query-to-stable-results, keyboard-to-visible response, provider CPU/PSS, idle wakeups and cold/warm launch. Use synthetic data, no personal content. Candidate tests are policy tests only. All empirical acceptance OPEN. Next boot-to-session, login/lock and power lifecycle; G27-05 reference calibration remains blocked.

Sources: [Apple overview](https://support.apple.com/en-ie/guide/mac-help/mchlp1008/27/mac/27), [actions](https://support.apple.com/en-ie/guide/mac-help/mchl4953dfeb/27/mac/27), [GNOME providers](https://developer.gnome.org/documentation/tutorials/search-provider.html), [GIO launch](https://docs.gtk.org/gio/method.AppInfo.launch.html), [GDK clipboard](https://docs.gtk.org/gdk4/method.Clipboard.read_async.html), [data control](https://wayland.app/protocols/ext-data-control-v1).
