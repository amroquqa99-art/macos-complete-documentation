# `hw.bluetooth` — Bluetooth

**السلوك الموثّق / Documented behavior.** الاتصال بملحق Bluetooth يتطلب اقترانًا عند أول استخدام وقد لا تتطابق الحالة المتصّلة مع المسار المختار. / Pairing, connection and current use are distinct.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** قارن ملحق اختبار مقترنًا لكنه غير متصل، ثم اتصاله واستخدامه. / Log paired, connected and in-use states separately.

**الأدلة / Evidence:** `input.devices`, `shell.control-interaction`. [سجل الأدلة / Registry](../SOURCES.json).
