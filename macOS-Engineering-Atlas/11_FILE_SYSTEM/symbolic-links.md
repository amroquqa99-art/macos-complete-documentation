# `fs.symbolic-links` — Symbolic Links

**السلوك الموثّق / Documented behavior.** POSIX links هدفها يتبع مسارًا؛ تعالى النظام يحتاج سياسة خاصة بالروابط المكسورة. / POSIX link resolution and broken-link handling are distinct.

**رصد مرجعي / Reference fixture.** أنشئ link صالحًا ثم اهدفًا محذوفًا وسجّل النتيجة المتوقعة في الواجهة. / Create a valid link then a dangling one and record the interface outcome.

**الأدلة / Evidence:** `fs.filemanager`. [سجل الأدلة / Registry](../SOURCES.json).
