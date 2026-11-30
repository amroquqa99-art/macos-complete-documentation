# `shell.menu-bar` — Menu bar

**Contract / العقد.** شريط أعلى الشاشة يجمع قائمة Apple وقوائم التطبيق النشط وعناصر الحالة ومدخلَي Control Center وNotification Center. التاريخ والوقت يفتحان Notification Center. إعداد الإخفاء التلقائي يتيح إظهاره عند الحافة العليا. / The top bar combines system commands, active-app commands, status items and system entry points. Date/time opens Notification Center; auto-hide can reveal the bar at the top edge.

**Boundaries / الحدود.** افصل تغيّر التطبيق النشط عن ظهور الشريط وإعادة ترتيب عناصر الحالة. لا تفترض أن كل عنصر يَظهر عند نقص المساحة أو أن الدليل يثبت انعكاس ترتيب العناصر في RTL. / Track activation, visibility and item placement independently. Overflow priority, RTL order, geometry and reveal latency are unmeasured.

**Evidence and acceptance / الدليل والقبول.** `shell.menu-bar-regions`, `shell.status-items`. في `SHELL-01` بدّل بين تطبيقين، ثم فعّل الإخفاء واختبر الحافة بصورة مستقلة. / Switch apps, verify visible commands follow activation, then test auto-hide separately.
