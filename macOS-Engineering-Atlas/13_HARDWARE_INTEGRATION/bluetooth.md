# `hw.bluetooth` — Bluetooth

**السلوك الموثّق / Documented behavior.** الاتصال بملحق Bluetooth يتطلب اقترانًا عند أول استخدام وقد لا تتطابق الحالة المتصّلة مع المسار المختار. / Pairing, connection and current use are distinct.

**رصد مرجعي / Reference fixture.** قارن ملحق اختبار مقترنًا لكنه غير متصل، ثم اتصاله واستخدامه. / Log paired, connected and in-use states separately.

**الأدلة / Evidence:** `input.devices`, `shell.control-interaction`. [سجل الأدلة / Registry](../SOURCES.json).
