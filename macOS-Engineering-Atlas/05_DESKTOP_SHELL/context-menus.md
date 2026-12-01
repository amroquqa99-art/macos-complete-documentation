# `shell.context-menus` — Context menus

**Contract / العقد.** `NSMenu.popUpContextMenu(_:with:for:)` يربط القائمة بالحدث والعرض. مثال سطح المكتب: Control-click يكشف Use Stacks أو Group Stacks By أو Show View Options حيث تنطبق. / The AppKit API takes a menu, event and view; desktop actions illustrate target-specific availability.

**Boundaries / الحدود.** قائمة السياق ليست قائمة التطبيق الرئيسية؛ اختبر تغيّر الهدف وإلغاء الفتح، ولا تفترض موضعًا دقيقًا عند حدود الشاشة أو دعم المسار نفسه للوحة المفاتيح. / Menu target and invocation are explicit; edge geometry and keyboard routes need fixtures.

**Evidence and acceptance / الدليل والقبول.** `shell.context-menu-event`, `apple.shell.stacks`. `SHELL-14`: افتح القائمة فوق خلفية سطح المكتب ثم فوق تطبيق اختبار وقارن الأوامر، وافصل التفعيل عن الإلغاء. / Compare different targets and dismissal with no dispatch.

## G27-06 — Shared interaction semantics (partial)

- `g27-06.context-role`: HIG distinguishes context-specific frequently used commands from comprehensive app menus and supports keyboard-command labels.

Independent Linux candidate: Resolve action IDs against a snapshot of the selected target, revalidate when triggered. Submenus and labels are projections; a disabled or removed command must not execute. Close menu on cancellation, never trigger a default action simply on dismissal.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.menu-validation`: AppKit validates menu items after the delegate update callback; incremental population is available for slow menus. Independent Linux candidate: Build snapshot then validate command state and target again before dispatch; reject stale results.
- `g27-17.context`: Context menus provide actions related to the current item; guidance places destructive commands at the end and identifies their role. Independent Linux candidate: Use stable item ID and context generation; no destructive default when dismissed.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-menu`: Secondary-clicking an app icon opens system and custom Dock menu items. System items vary with app open state; custom actions should also be available in menu bar or app UI. applicationDockMenu supplies the app menu.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
