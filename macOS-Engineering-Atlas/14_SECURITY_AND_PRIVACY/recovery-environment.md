# `security.recovery-environment` — Recovery Environment

**السلوك الموثّق / Documented behavior.** بيئة Recovery مستقلة عن جلسة سطح المكتب وتوفر إصلاحًا واستعادة وإعادة تثبيت. بعض المسارات لها متطلبات اعتماد أو اتصال. / Recovery is separate from the desktop session; repair, restore and reinstall have their own prerequisites.

**رصد مرجعي / Reference fixture.** افتح أدوات الاسترداد على جهاز اختبار وسجّل ما يظهر ثم اخرج دون تعديل الأقراص. / Inventory tools on an authorized lab device and exit without disk changes.

**الأدلة / Evidence:** `security.recovery`, `security.boot-chain`. [سجل الأدلة / Registry](../SOURCES.json).
