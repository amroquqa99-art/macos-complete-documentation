# `hw.audio-devices` — Audio Devices

**السلوك الموثّق / Documented behavior.** يمكن اختيار جهاز للإخراج وآخر للإدخال أو مؤثرات النظام؛ لا تثبت قائمة الجهاز أنه يشغّل صوتًا. / Listed devices and selected audio paths differ.

**رصد مرجعي / Reference fixture.** سجّل جهاز الإخراج الابتدائي، وبدّل إلى جهاز صوت اختباري، وتحقق من وصول إشارة اصطناعية. أعد الجهاز الابتدائي بعد الرصد. / Record the initial output device, route a synthetic signal to a supported test device, then restore the initial device.

**الأدلة / Evidence:** `sound.settings`, `service.audio-hardware`. [سجل الأدلة / Registry](../SOURCES.json).
