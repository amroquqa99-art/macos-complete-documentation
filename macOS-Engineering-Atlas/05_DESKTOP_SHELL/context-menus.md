# `shell.context-menus` — Context menus

**Contract / العقد.** `NSMenu.popUpContextMenu(_:with:for:)` يربط القائمة بالحدث والعرض. مثال سطح المكتب: Control-click يكشف Use Stacks أو Group Stacks By أو Show View Options حيث تنطبق. / The AppKit API takes a menu, event and view; desktop actions illustrate target-specific availability.

**Boundaries / الحدود.** قائمة السياق ليست قائمة التطبيق الرئيسية؛ اختبر تغيّر الهدف وإلغاء الفتح، ولا تفترض موضعًا دقيقًا عند حدود الشاشة أو دعم المسار نفسه للوحة المفاتيح. / Menu target and invocation are explicit; edge geometry and keyboard routes need fixtures.

**Evidence and acceptance / الدليل والقبول.** `shell.context-menu-event`, `apple.shell.stacks`. `SHELL-14`: افتح القائمة فوق خلفية سطح المكتب ثم فوق تطبيق اختبار وقارن الأوامر، وافصل التفعيل عن الإلغاء. / Compare different targets and dismissal with no dispatch.

## G27-06 — Shared interaction semantics (partial)

- `g27-06.context-role`: HIG distinguishes context-specific frequently used commands from comprehensive app menus and supports keyboard-command labels.

Independent Linux candidate: Resolve action IDs against a snapshot of the selected target, revalidate when triggered. Submenus and labels are projections; a disabled or removed command must not execute. Close menu on cancellation, never trigger a default action simply on dismissal.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.
