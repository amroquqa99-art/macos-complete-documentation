# Golden Gate 27 — Experience parity / تطابق التجربة

**Priority as of 2026-12-01:** Current macOS 27.2.1 (26B131), not historical completeness, is the active deliverable. Preserve prior research and L08/L09 gates. [Apple release](https://developer.apple.com/news/releases/?id=11092026d) · [Family guidance](https://support.apple.com/en-us/127257). Beta, server rollout, region, account, hardware and language-dependent features are separate configurations, not baseline promises.

## Execution order / ترتيب التنفيذ

- P0: visible shell, visual system, windows, motion, Dock, menu bar, Control/Notification Center, Spotlight, Spaces, Mission Control, Stage Manager, gestures, keyboard, focus and accessibility, Finder, everyday settings and key supporting frameworks. Cross-toolkit applications are part of the experience.
- P1: other applications, files and services, hardware, permissions, audio, ecosystem and recovery.
- P2: internal architecture where it affects fidelity, reliability, security or performance. Rewriting Darwin is not required to mimic a desktop.
- DEFER_HISTORY: historical archaeology except where needed to establish present behavior. No historical acceptance gate is deleted.

[Component queue](G27_EXPERIENCE_QUEUE.csv): all 390 catalogued components, P0 166, P1 192, P2 23, DEFER_HISTORY 9. Every acceptance state is OPEN. Reconcile discoveries with official 27 guide and a clean installation; add missing IDs. Counts do not measure completeness.

## Per-feature engineering deliverable

Record reference build and configuration (hardware, display scale/refresh, input, locale, region, account, accessibility), source IDs, screen anatomy and all applicable states (normal, hover, pressed, focused, inactive, disabled, busy, empty, error, offline, interrupted), geometry in points and pixels, semantic colors, materials, shadows, typography, motion and interruption, input, shortcuts, gestures, actual effects, settings and persistence, service/security boundaries, Linux implementation owner and fallback, performance scenario, verification and unknowns. Explicitly mark non-applicable fields.

Tokens are surface-specific. Measurements need units, raw capture digest, sample count, method, device, uncertainty and provenance. Keep unknown reference values null; candidate design defaults are separate. Use original or appropriately licensed assets; no redistribution of unlicensed Apple fonts, icons or other assets.

## Linux handoff / قابلية التطبيق

Initial target candidate Fedora 45 + GNOME/Mutter Wayland; probe installed versions, GPU driver and session capabilities. KDE/KWin or a dedicated compositor is a fallback decision only after feasibility tests. One owner per session operation.
- Shell extension for shell-owned surfaces; compositor-owned operations only through supported integration.
- Application-owned GTK/Qt/web widgets with shared semantic tokens and adapters; CSS cannot uniformly override all applications.
- Authorized services for search, notification, audio, power, settings, file operations and clipboard.
- Distinguish equivalent local functions from unsupported Apple services, proprietary protocols and hardware.

Each slice must include version pins, dependency/conflict matrix, reversible configuration, automated tests and rollback. Test compositor upgrades, crash/restart, GPU fallback, missing monitors. No changes to the user's live machine in this research pass.

## Smoothness and performance

Use actual presentation timestamps. Probe presentation-time protocol; its clock is not automatically the input-event clock. Use calibrated high-speed capture when clocks cannot be related. Report p50/p95/p99 frame intervals, missed interval fraction, longest stall, CPU/GPU utilization, memory/PSS, VRAM, startup-to-interactive, idle wakeups and energy when observable. Record refresh/VRR, scale, light/dark, accessibility, thermal/power condition and workload. Compare unmodified Linux and measured Mac under matched scenarios, with at least five runs per configuration and cold/warm state separately.

Initial candidate goals (not Apple measurements): for a scripted continuous animation on a fixed-refresh display, p95 interval <= 1.1 periods, p99 <= 2 periods, fraction of intervals exceeding 1.5 periods <= 1%; avoid persistent idle polling. These are provisional engineering targets, not measured parity. VRR needs a separate analysis. Measure latency and resource overhead separately; degrade expensive material effects before sacrificing input feedback and usability.

## Acceptance

1. Evidence and release scope audit; no mixed 26/27 tokens.
2. Calibrated Mac and Linux captures, paired geometry and frame traces; preregister tolerances.
3. Event trace equivalence, focus, gestures, cancellation, keyboard, RTL, accessibility, multi-display and error paths.
4. Performance/resource test with reproducible environment and workload manifest.
5. Named host adapter, rollback, passing tests, observed target behavior, independent reviewer and documented unsupported boundaries.

Do not claim pixel-perfect, feature-complete or accepted based on a source count, screenshot, CI or policy-model test. Hardware reference and independent reviewer remain blocked.

## G27-01 first evidence batch

Direct sources: [WWDC26 State of the Union](https://developer.apple.com/videos/play/wwdc2026/102/?id=506), [Modernize your AppKit app](https://developer.apple.com/videos/play/wwdc2026/289/?time=0), [release changes](https://support.apple.com/en-us/127257). [Instruments 27](https://developer.apple.com/videos/play/wwdc2026/268/) and [presentation-time](https://wayland.app/protocols/presentation-time) indexed excerpts are profiling/backend guidance, not measured host capabilities. Registry IDs g27.* map to seven component records.

Reference fixtures (unexecuted): glass over simple/complex backdrops across appearance and accessibility settings; active/inactive windows, nested corners and layered icons; scroll under title/toolbar/sidebar at narrow/wide widths; click glass with mouse/keyboard, cancel and re-trigger; relaunch after missing monitor or document; Spotlight cancellation and excluded apps. Next: shell settings and state transitions; token capture and motion/performance instrumentation; daily workflows and remaining apps/services. [Acceptance matrix](ACCEPTANCE_MATRIX.md) remains authoritative.

## G27-04 rendering and calibration handoff

[Rendering contracts](G27_04_VISUAL_MOTION_RENDERING_CONTRACTS.md) and [reference token register](23_DESIGN_TOKENS/g27-reference-calibration.json). Fedora package index lists GNOME Shell 51.1-1.fc45 for Fedora 45 (2026-12-01 indexed result); direct generic overview was older. Probe actual installed GNOME/Mutter, toolkit, GPU and protocol versions before choosing APIs. Never treat rolling GTK/Qt documentation as proof of installed support. G27-05 empirical capture is hardware-blocked; documentary P0 work may continue independently.

## G27-06 shared interaction layer

[Shared control and interaction contracts](G27_06_UNIFIED_CONTROLS.md) and [control catalog](23_DESIGN_TOKENS/g27-control-contracts.json). Apply one semantic action and state model across shell and cooperating GTK/Qt clients; nonparticipating apps require separately tested adapters or native fallback. These are independent contracts, not measured Apple geometry. G27-05 remains open.

## G27-07 typography, assets and display handoff

[Typography and display contracts](G27_07_TYPOGRAPHY_DISPLAY.md) · [published text styles](23_DESIGN_TOKENS/g27-published-text-styles.json). Apple HIG values are authoring guidance, not measured shell-specific typography. Select and pin licensed independent assets after visual and shaping tests; preserve text scaling, display scale and locale as independent settings. Runtime metrics still require paired capture.

## G27-08 Finder handoff

[File workflows and implementation contracts](G27_08_FINDER_WORKFLOWS.md). Preserve prior L08a–c Finder evidence. Separate navigation, projection, preview, index and file mutation. Test GIO/GVfs capability per mount, not by OS name. No Apple file-provider or private Finder compatibility implied.

## G27-09 System Settings handoff

[Settings and service contracts](G27_09_SETTINGS_CONTRACTS.md) · [candidate setting catalog](23_DESIGN_TOKENS/g27-settings-catalog.json). Keep UI preference, backend owner, authorization, requested and confirmed values separate; staged changes are not global transactions. The macOS 27 Appearance guide has specific mode, folder-color, sidebar-size and scroll-bar rules. Other pane entries are implementation candidates, not a verified full Mac inventory.

## G27-10 keyboard and accessibility handoff

[Keyboard contracts](G27_10_KEYBOARD_ACCESSIBILITY.md) · [shortcut registry](23_DESIGN_TOKENS/g27-shortcut-contracts.json). Separate shell, app, widget, Full Keyboard Access and IME contexts; effective Linux triggers remain unbound until host capability and conflict checks. No blanket modifier remap or global capture. Orca is a candidate accessibility provider, not VoiceOver parity.

## G27-11 Spotlight handoff

[Search, actions and clipboard contracts](G27_11_SPOTLIGHT_ACTIONS.md) · [capability inventory](23_DESIGN_TOKENS/g27-search-capabilities.json). Route providers by consent and scope, do not dispatch actions from search strings. GNOME SearchProvider2 is a candidate local provider interface, not a complete Spotlight replacement. Clipboard history requires an authorized compositor route; no bypass for unavailable capability. Optional AI is separate from baseline search.

## G27-12 lifecycle and resource handoff

[Lifecycle and power contracts](G27_12_LIFECYCLE_POWER.md) · [capability and fixture catalog](23_DESIGN_TOKENS/g27-lifecycle-capabilities.json). Separate firmware, disk unlock, greeter, lock, sleep, wake and session termination; never fake authorization or completion. Resource goals are Linux targets, not reference measurements. All 42 fixtures unexecuted; host and independent verification pending.

## G27-13 source federation and displays

[Source federation](21_EVIDENCE_LIBRARY/G27_SOURCE_FEDERATION.md) · [Display/release and benchmark evidence](G27_13_DISPLAY_AND_RELEASE_EVIDENCE.md). Historical G27-13 snapshot: 378 components, 48 source records, 13 direct editorial image URLs and 155 gallery selectors. Superseded by G27-18's 390-component and source-audit counts. These are not measured reference coverage; no native 26B131 captures in this batch. All 378 acceptance states remain OPEN. Reconcile additional discoveries, including Stickies, with the catalog after evidence audit.

## G27-14 — Typed evidence and Deep Research integration

[Interaction contracts and evidence types](G27_14_TYPED_EVIDENCE_AND_INTERACTION.md). G27-13 merged after passing Verify Media. 63 sources, 15 direct editorial links, 155 gallery selectors, 19 scoped claims linked to 57 components, 378 provisionally classified rows; 133 visual-required rows lack a visual link, 130 do not have visual as primary evidence. All gates OPEN. Priority: direct gallery media resolution, detailed per-record review and native capture.

## G27-15 — Native app states and gallery extraction

[State contracts and resolver](G27_15_NATIVE_APP_STATES_AND_GALLERY.md). Supplemental state evidence; no image promotion or runtime acceptance. Stickies confirmed discovery candidate awaiting canonical catalog migration.

## G27-16 — Native inventory reconciliation

[Scoped inventory](21_EVIDENCE_LIBRARY/g27-native-inventory.json) adds 12 initial application records: five current-guide entries, five optional applications and two legacy profiles. Presence on 26B131 is unverified; optional and legacy profiles are not mandatory clean-install gates. The source directory now has 75 records, including scope-specific duplicate URLs, and 156 named gallery selectors. No new verified image binaries.

## G27-17 — Control microstates

[Microstate contracts](G27_17_CONTROL_MICROSTATES.md): 14 indexed official claims, 38 proposed fixtures across 16 controls, 16 updated component records. No measured reference timings or geometry; empirical gates remain OPEN.

## G27-18 — Visual measurement and source audit

[Visual measurement and source audit](G27_18_VISUAL_MEASUREMENT.md) · [exact image/reference registry](23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [45-fixture measurement protocol](23_DESIGN_TOKENS/g27-18-measurement-protocol.json). Added 35 source records, 15 claims and 84 relations; extended 52 component records. Current federation: 124 source routes; 15 direct editorial images; four additional reference-image links. Crucially, the 156 legacy 512 Pixels gallery labels are marked UNVERIFIED_ROUTE because the current parent index lists macOS 26 as newest and the macOS 27 route was not verified. Do not count them as images. Apple HIG typography reference (13 pt default, 10 pt minimum and 11 built-in styles), material/color/motion rules and AppKit point-to-backing-pixel conversion are recorded. All 45 fixtures unexecuted; no measured pixels, colors, blur, shadow or timing values. All acceptance remains OPEN.

## G27-19 — Window chrome and Liquid Glass integration

[G27-19 detailed specification](G27_19_WINDOW_GLASS_CHROME.md) · [API contracts and 44 fixtures](23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json). Adds 16 official Apple sources, 15 claims, 28 component cross-references and 44 unexecuted fixtures. Source directory 140; global registry 763 sources / 1201 claims / 1489 relations. Covers macOS 27's consistent tighter window radius (numeric value unknown), edge-to-edge refracting sidebars, accent tint, Show Borders, toolbar scroll-edge behavior, five toolbar styles, system overflow, item groups, split-view separator precedence and RTL titlebar direction. All empirical dimensions and state observations remain OPEN.

## G27-20 — Menu bar and app menus

[Menu bar and menus specification](G27_20_MENU_BAR_MENUS.md) · [machine-readable contract and 44 fixtures](23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json). Added 15 official sources, 13 claims, 37 relations and 15 component record references. Current global registry: 778 sources / 1214 claims / 1526 relations; source federation 155 routes. Menu item image visibility defaults to automatic and depends on system configuration; no blanket hidden-icons assumption. Covers menu ordering, app/File/Edit/Format/View/Window/Help semantics, menu lifecycle, status item overflow, MenuBarExtra styles, RTL shortcuts and full-screen presentation. All 44 fixtures remain OPEN and unexecuted.

## G27-21 — System overlays and search

[G27-21 system-surface specification](G27_21_DOCK_OVERLAYS_SPOTLIGHT.md) · [machine-readable contracts and 67 fixtures](23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json). Added 26 sources, 23 claims, 88 evidence relations and 27 component references. Global registry: 804 sources / 1237 claims / 1614 relations; source federation 181 routes. Covers Dock user settings and tile APIs; Control Center module editing, privacy indicators and WidgetKit controls; Notification Center gestures, grouping, settings, permission, interruption and summary gates; Spotlight browse modes/shortcuts/on-device index privacy; Siri AI language/region/hardware gates; and native Mac-authored Live Activities as macOS 27.3+ only; iPhone-mirrored Live Activities are supported from macOS Tahoe 26+. Arabic is not in Apple's published Apple Intelligence or Siri AI language lists. All 67 fixtures remain OPEN and unexecuted.

## G27-22 — Continuity and iCloud

[G27-22 full specification](G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable feature contracts, compatibility matrix, sixteen image references and 84 fixtures](23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json). Added 29 sources, 51 typed claims, 119 evidence relations and 26 component references. Current registries: 833 sources / 1288 claims / 1733 relations; 210 federated source routes; 390 catalogued components. Separates Handoff, Universal Clipboard, AirDrop, iCloud Drive, Universal Control, Sidecar, iPhone Mirroring, Continuity Camera, AirPlay, Auto Unlock and Instant Hotspot. Version-gates macOS 27 Sidecar direct touch and iPhone Mirroring resize; AirDrop code is correctly marked inherited from 26.2+. All 84 fixtures remain OPEN and unexecuted; all images are reference links, not 26B131 captures. CI passed; PR #66 merged to main.

## G27-23 — Native applications and macOS 27 workflows

[G27-23 full specification and exact image references](G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts and 68 fixtures](23_DESIGN_TOKENS/g27-23-native-app-contracts.json). Added 30 source routes, 28 typed claims, 35 relations and 12 direct image references. Global registries: 864 sources / 1316 claims / 1768 relations; 242 federated routes; 390 components. Extends Finder, Safari, Mail, Calendar, Notes, Photos, Preview and Activity Monitor. Distinguishes official marketing/support images, independent release/beta screenshots and legacy Tahoe 26 support captures. All 68 fixtures remain OPEN; no reference/target capture or measured result.

## G27-24 — Security, privacy and trust boundaries

[Security/privacy engineering atlas](G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Adds 33 scoped Apple source records, 32 claims, three new components (Full Disk Access, Lockdown Mode, Application Firewall) and 53 proposed fixtures. Global registries: **897 sources / 1348 claims / 1834 relations**; federated directory **275 sources**; component catalog **393**. The 27.3 beta 2 permission split and folder-level grants remain beta-only; stable baseline remains 27.2.1 / 26B131. Fixtures: 47 stable-scope, one synthetic-only, four beta-only, one policy-review-only. All are NOT RUN / OPEN; no reference or Fedora host tests have been executed. No host security controls were changed.
