# `fs.hierarchy` — Hierarchy

**السلوك الموثّق / Documented behavior.** مجلدات النظام لها أدوار خاصة؛ سحب تطبيق خارج Applications قد ينشئ aliasًا بدل نقله. / Standard folders have roles; moving an app out of Applications creates an alias.

**رصد مرجعي / Reference fixture.** قارن نقل ملف عادي وتطبيق، وسجّل المسار والحالة، ثم أعد الوضع الأصلي. / Compare moving an ordinary file and an app; record path and state, then restore.

**الأدلة / Evidence:** `fs.hierarchy`, `fs.filemanager`. [سجل الأدلة / Registry](../SOURCES.json).
