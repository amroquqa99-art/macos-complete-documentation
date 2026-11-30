# `security.secure-boot` — Secure Boot

**السلوك الموثّق / Documented behavior.** تتحقق سلسلة الإقلاع على Apple silicon من مكوّنات النظام وسياسة بدء التشغيل. الوصول إلى شاشة الدخول لا يكشف نتائج كل تحقق داخلي. / Apple silicon verifies startup components and policy; reaching login does not expose each verification decision.

**رصد مرجعي / Reference fixture.** وثّق المنصة والبناء ومسار بدء تشغيل عادي دون تغيير السياسة. / Record platform, build and normal startup without changing policy.

**الأدلة / Evidence:** `security.boot-chain`. [سجل الأدلة / Registry](../SOURCES.json).
