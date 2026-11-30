# `shell.context-menus` — Context menus

**Contract / العقد.** `NSMenu.popUpContextMenu(_:with:for:)` يربط القائمة بالحدث والعرض. مثال سطح المكتب: Control-click يكشف Use Stacks أو Group Stacks By أو Show View Options حيث تنطبق. / The AppKit API takes a menu, event and view; desktop actions illustrate target-specific availability.

**Boundaries / الحدود.** قائمة السياق ليست قائمة التطبيق الرئيسية؛ اختبر تغيّر الهدف وإلغاء الفتح، ولا تفترض موضعًا دقيقًا عند حدود الشاشة أو دعم المسار نفسه للوحة المفاتيح. / Menu target and invocation are explicit; edge geometry and keyboard routes need fixtures.

**Evidence and acceptance / الدليل والقبول.** `shell.context-menu-event`, `apple.shell.stacks`. `SHELL-14`: افتح القائمة فوق خلفية سطح المكتب ثم فوق تطبيق اختبار وقارن الأوامر، وافصل التفعيل عن الإلغاء. / Compare different targets and dismissal with no dispatch.
