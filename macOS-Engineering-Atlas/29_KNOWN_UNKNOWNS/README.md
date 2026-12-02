# الفجوات المعروفة / Known unknowns

| Gap | Missing evidence / الدليل الناقص | Closure / الإغلاق |
|---|---|---|
| `reference.clean-install` | An untouched `26B131` install and setup choices / تثبيت نظيف موثّق | Record defaults before any preference changes / سجّل الافتراضات قبل التعديلات |
| `dock.geometry-motion` | Calibrated reference frames / إطارات معايرة | Run the [capture protocol](../22_MEASUREMENTS/dock.md) / طبّق بروتوكول القياس |
| `dock.priority` | Real events for fullscreen, drag, menu, VoiceOver and display loss / حالات أولوية غير مرصودة | Add scoped traces after capture / أضف مسارات بعد الرصد |
| `xnu.shipping-map` | Publication-to-build mapping / ربط الشيفرة بالبناء | Obtain a source tag or vendor evidence specific to `26B131` / اطلب دليلاً خاصاً بالبناء |
| `app.inventory` | Clean-install app inventory with hardware and region variants / جرد تطبيقات التثبيت النظيف | Compare inventory against the Apple guide and add per-app records / طابق الجرد واكتب سجلاً لكل تطبيق |
| `linux.feature-map` | Per-component platform capability evidence / أدلة القدرات لكل مكوّن | Extend the independent translation layer after each record / وسّع طبقة التنفيذ بعد كل سجل |
| `security.26B131-permission-ui` | Exact first-use prompts, focus order, dialog geometry and revocation behavior for the stable reference / حوارات الأذونات والهندسة والتراجع | Run fixtures on disposable `26B131` account, record app identity/resource/locale and restore every state / اختبر في حساب مرجعي مؤقت وسجّل الهوية والمورد واللغة ثم أعد الحالة |
| `security.27.3-beta-final` | Whether beta-only per-folder grants and System & App Protection Override ship unchanged / ما إذا كانت صلاحيات Beta ستصدر كما هي | Recheck final 27.3 release and its build; do not use beta evidence for stable acceptance / أعد التحقق من النسخة النهائية ولا تستخدم دليل Beta للمستقر |
| `security.firewall-fedora` | Active firewall backend, zones, interfaces and service policies on the target host / محرك الجدار الناري والمناطق والواجهات | Read-only probe the actual host before designing an adapter; no firewall write without explicit user authorization / افحص المضيف للقراءة فقط قبل اختيار طبقة التنفيذ |
| `security.agent-least-privilege` | Actual per-resource portal and background-task receipts for the AI agent / إيصالات الإذن الدقيق والمهام الخلفية للوكيل | Prototype in an isolated test account; no default Full Disk Access, broad root, or silent sensor permission / اختبر بحساب معزول دون وصول كامل افتراضي أو صلاحيات root واسعة |
| `security.tcc-internal` | 26B131-specific internal permission-store schema is not established / مخطط قاعدة القرارات الداخلية غير موثق لهذا البناء | Do not infer or depend on private database schema; use public API and observable consent behavior / لا تعتمد على مخطط خاص واستخدم الواجهات والسلوك المرئي |
