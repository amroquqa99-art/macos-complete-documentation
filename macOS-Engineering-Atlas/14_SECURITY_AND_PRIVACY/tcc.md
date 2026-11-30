# `security.tcc` — TCC

**السلوك الموثّق / Documented behavior.** يرتبط القرار بهوية التطبيق والمورد وسياسة الوصول. توثّق المصادر نموذج الخصوصية المرئي، ولا تحدّد بنية تخزين القرارات لهذا البناء. / The observable consent and access policy is resource-specific; these sources do not establish the build's internal decision storage.

**رصد مرجعي / Reference fixture.** اختبر القبول والرفض في سياقين اختباريين مستقلين بلا قرار سابق، ثم تخلّص من سياقي الاختبار. سجّل نتيجة الطلب دون تسجيل صوت شخص. / Compare allow and deny in two independent disposable test contexts with no prior decision. Discard both contexts afterward and record the outcome without recording anyone.

**الأدلة / Evidence:** `security.protected-data`, `security.privacy-settings`. [سجل الأدلة / Registry](../SOURCES.json).
