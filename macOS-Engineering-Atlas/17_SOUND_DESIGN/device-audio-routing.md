# `sound.device-audio-routing` — Device Audio Routing

**السلوك الموثّق / Documented behavior.** تتيح الإعدادات اختيار إخراج عام ومسار المؤثرات ومستوى الإدخال. القدرة على تعديل التوازن أو المستوى تعتمد على الجهاز. / System output, sound effects and input are separate controls; device capability matters.

**رصد مرجعي / Reference fixture.** ابدأ تشغيل عينة اختبار، بدّل إلى جهاز مصرح به ثم افصله، وسجّل المسار الاحتياطي إن ظهر. / Compare paths before/after output change and disconnect; fallback remains exploratory.

**الأدلة / Evidence:** `sound.settings`. [سجل الأدلة / Registry](../SOURCES.json).
