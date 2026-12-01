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
