# `shell.application-launcher` — App entry points

**Contract / العقد.** دليل macOS 27 يوثق فتح التطبيقات من Dock وعرض التطبيقات وSpotlight وSiri وRecent Items وFinder/Applications. / The macOS 27 guide documents multiple app entry points, including an apps view.

**Boundaries / الحدود.** الطلب يتعلق بالتطبيق لا بإطار معيّن؛ فتح تطبيق قيد التشغيل قد يختلف عن بدء عملية جديدة، ويخضع تعيين Space لخيارات مستقلة. لا تفترض تسمية أو هندسة Launchpad القديمة. / Separate launch request and app activation from window and Space policy; do not assume old Launchpad behavior.

**Evidence and acceptance / الدليل والقبول.** `shell.app-entry-points`, `windows.spaces-routing`. `SHELL-09`: تحقّق من التطبيق المستهدف عبر أكثر من مدخل، وسجّل إن كان قيد التشغيل وأين انتهت النافذة. / Test equivalent app identity and record warm/cold launch separately.

## G27-11 — Search, launcher and actions (partial)

- `g27-11.apps-toggle`: The rolling Apple keyboard guide documents Fn-Shift-A for Apps in Tahoe or later and Launchpad on earlier systems.
- `g27-11.visible-apps`: GIO app enumeration includes some entries excluded from display; should_show is needed for presentation filtering. Hidden entries are omitted.

Independent Linux candidate: Use stable desktop IDs and visibility rules; preserve app selection through index refresh, separate grid from search results. Probe Fn mapping; do not assume app launch implies focus or readiness.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menubarextra-scenes`: SwiftUI MenuBarExtra is a persistent menu-bar scene with automatic, menu and popover-like window styles. A menu-only utility app can terminate when its extra is removed; LSUIElement hides it from Dock and app switcher.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-running-recents`: Running-app indicators and suggested/recent apps are independent Dock settings; do not conflate a running indicator with an unread badge or recent-item tile.
- `g27-21.spotlight-browse-modes`: Spotlight exposes Applications, Files, Actions and Clipboard browse modes. Command-1..4 select them; Tab searches within an app; slash filters; Space opens Quick Look; Command reveals path; Return opens.
- `g27-21.spotlight-activity-indexing`: NSUserActivity.isEligibleForSearch defaults false and can donate user-initiated activity to the on-device index. CSSearchQuery searches the app's indexes; neither API is a public way to draw or skin the system Spotlight panel.
- `g27-21.siri-ai-capability-gate`: Siri AI beta on macOS 27 requires an Apple Intelligence-capable Mac (M1 or later, or MacBook Neo A18 Pro), matching device/Siri language and an eligible Apple Account region. It adds personal-context understanding, onscreen awareness and app actions.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
