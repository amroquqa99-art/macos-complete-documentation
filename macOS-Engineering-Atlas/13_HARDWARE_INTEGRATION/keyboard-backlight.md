# `hw.keyboard-backlight` — Keyboard Backlight

**السلوك الموثّق / Documented behavior.** إضاءة لوحة المفاتيح تدعم مستوى يدويًا وضبطًا تلقائيًا حسب الخمول أو الإضاءة عند توفر العتاد. / Manual intensity and auto policies require a backlit keyboard.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** سجّل المستوى الابتدائي والإعداد التلقائي، وقارن مستوىً يدويًا مع خيار الخمول على عتاد داعم. أعِد المستوى والخيار. / Record the initial level and automatic setting, compare manual intensity with the idle option on eligible hardware, then restore both.

**الأدلة / Evidence:** `hw.keyboard-light`. [سجل الأدلة / Registry](../SOURCES.json).
