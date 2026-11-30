# `hw.external-displays` — External Displays

**السلوك الموثّق / Documented behavior.** امتداد الصورة أو عكسها وتحديد الرئيسية خيارات منفصلة؛ عدد الشاشات خاص بالطراز. / Mirroring, extension and main-display assignment are distinct and model constrained.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** قارن شاشتين مع تسجيل المنفذ والمحوّل ومقياس كل عرض. / Record ports, adapters, output mode and per-display scale.

**الأدلة / Evidence:** `hw.displays`, `windows.display-work-area`. [سجل الأدلة / Registry](../SOURCES.json).
