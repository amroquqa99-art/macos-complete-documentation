# الفجوات المعروفة / Known unknowns

| Gap | Missing evidence / الدليل الناقص | Closure / الإغلاق |
|---|---|---|
| `reference.clean-install` | An untouched `26B131` install and setup choices / تثبيت نظيف موثّق | Record defaults before any preference changes / سجّل الافتراضات قبل التعديلات |
| `dock.geometry-motion` | Calibrated reference frames / إطارات معايرة | Run the [capture protocol](../22_MEASUREMENTS/dock.md) / طبّق بروتوكول القياس |
| `dock.priority` | Real events for fullscreen, drag, menu, VoiceOver and display loss / حالات أولوية غير مرصودة | Add scoped traces after capture / أضف مسارات بعد الرصد |
| `xnu.shipping-map` | Publication-to-build mapping / ربط الشيفرة بالبناء | Obtain a source tag or vendor evidence specific to `26B131` / اطلب دليلاً خاصاً بالبناء |
| `app.inventory` | Clean-install app inventory with hardware and region variants / جرد تطبيقات التثبيت النظيف | Compare inventory against the Apple guide and add per-app records / طابق الجرد واكتب سجلاً لكل تطبيق |
| `linux.feature-map` | Per-component platform capability evidence / أدلة القدرات لكل مكوّن | Extend the independent translation layer after each record / وسّع طبقة التنفيذ بعد كل سجل |
