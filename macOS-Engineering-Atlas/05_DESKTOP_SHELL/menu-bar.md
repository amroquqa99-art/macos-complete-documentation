# `shell.menu-bar` — Menu bar

**Contract / العقد.** شريط أعلى الشاشة يجمع قائمة Apple وقوائم التطبيق النشط وعناصر الحالة ومدخلَي Control Center وNotification Center. التاريخ والوقت يفتحان Notification Center. إعداد الإخفاء التلقائي يتيح إظهاره عند الحافة العليا. / The top bar combines system commands, active-app commands, status items and system entry points. Date/time opens Notification Center; auto-hide can reveal the bar at the top edge.

**Boundaries / الحدود.** افصل تغيّر التطبيق النشط عن ظهور الشريط وإعادة ترتيب عناصر الحالة. لا تفترض أن كل عنصر يَظهر عند نقص المساحة أو أن الدليل يثبت انعكاس ترتيب العناصر في RTL. / Track activation, visibility and item placement independently. Overflow priority, RTL order, geometry and reveal latency are unmeasured.

**Evidence and acceptance / الدليل والقبول.** `shell.menu-bar-regions`, `shell.status-items`. في `SHELL-01` بدّل بين تطبيقين، ثم فعّل الإخفاء واختبر الحافة بصورة مستقلة. / Switch apps, verify visible commands follow activation, then test auto-hide separately.

## G27-02 — Current shell behavior (partial)

- `g27-02.overflow`: When available width is insufficient, the 27 release article describes a compact indicator that exposes hidden menu-bar items on activation.
- `g27-02.battery-layout`: The September review reports an optional percentage inside the battery icon and a revised rounded shape; patch-build geometry is not established.
- `g27-02.overflow-conflict`: The September review reports notch-related hiding rather than an accessible overflow treatment. Preserve as a potential version/configuration conflict with the official overflow article.

Candidate Linux contract: Separate stable item order from visible projection and reserved safe areas. Candidate overflow list preserves hidden item access and keyboard focus. Do not equate a notch with overflow priority; compare 27.0 and 27.2.1 across notched and external displays. Battery text must remain accessible.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.
