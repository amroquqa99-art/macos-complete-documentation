# `edge.active-application-menu` — Active Application Menu

**السلوك الموثّق / Documented behavior.** ترتبط قائمة التطبيق بالتطبيق النشط؛ توصي Apple بتعطيل الإجراء غير المتاح مع إبقائه ظاهرًا. / The bar exposes active-app menus; Apple guidance favors disabling unavailable commands while keeping them visible.

**رصد مرجعي / Reference fixture.** بدّل بين تطبيقين وكرّر بعد إغلاق آخر نافذة إن بقي التطبيق نشطًا؛ سجّل العنوان وإتاحة الأوامر. / Switch apps and repeat after last-window close where the app stays active; capture title and command availability.

**الأدلة / Evidence:** `shell.menu-bar-regions`, `edge.menu-commands`. [سجل الأدلة / Registry](../SOURCES.json).
