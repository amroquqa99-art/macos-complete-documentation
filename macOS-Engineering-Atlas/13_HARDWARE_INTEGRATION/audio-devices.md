# `hw.audio-devices` — Audio Devices

**السلوك الموثّق / Documented behavior.** يمكن اختيار جهاز للإخراج وآخر للإدخال أو مؤثرات النظام؛ لا تثبت قائمة الجهاز أنه يشغّل صوتًا. / Listed devices and selected audio paths differ.

**رصد مرجعي / Reference fixture.** بدّل إلى جهاز صوت اختباري وتحقق من وصول إشارة اصطناعية. / Route a synthetic signal to a supported test device.

**الأدلة / Evidence:** `sound.settings`, `service.audio-hardware`. [سجل الأدلة / Registry](../SOURCES.json).
