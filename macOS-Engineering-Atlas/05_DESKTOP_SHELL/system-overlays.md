# `shell.system-overlays` — System overlays

**Scoped example / المثال الموثق:** لوحة Accessibility Shortcuts. `Option-Command-F5` يظهر اللوحة عند ضبط عدة ميزات؛ مع ميزة واحدة يبدّلها مباشرة دون إظهارها. يمكن إغلاق اللوحة بالنقر خارجها. / The Accessibility Shortcuts panel is a scoped example: a single configured feature toggles directly; multiple features expose a panel that can be dismissed by clicking outside.

**Boundaries / الحدود.** لا توجد قاعدة موحدة مثبتة لطول بقاء overlays أو أولويتها. هندسة HUD للصوت والسطوع على `26B131` ليست مقاسة. / Do not generalize timing or z-order to other overlays; volume and brightness HUD geometry remains unmeasured.

**Evidence and acceptance / الدليل والقبول.** `shell.overlay-shortcut-branch`. `SHELL-17`: قارن اختيار ميزة واحدة مع اختيار ميزتين، ثم افحص إغلاق اللوحة وحالة كل ميزة. / Exercise both configuration branches and distinguish dismissal from a toggle.
