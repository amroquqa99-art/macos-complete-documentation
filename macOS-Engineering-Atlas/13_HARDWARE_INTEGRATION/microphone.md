# `hw.microphone` — Microphone

**السلوك الموثّق / Documented behavior.** مقياس مستوى الإدخال غير مؤشر الخصوصية الذي يصف الاستخدام. سجّل الإذن ومسار الإدخال والمستوى منفصلة. / Input meter, app permission and privacy indication describe different states.

**رصد مرجعي / Reference fixture.** ابدأ من حالة إذن معروفة، واختبر ميكروفونًا مصرحًا به ثم ارفض تطبيق اختبار في سياق تطبيق مستقل، وسجّل المؤشر دون كلام شخصي. أعِد إذن التطبيق إلى حالته الابتدائية. / Start from a known permission state, compare permitted and denied use in a separate app context, then restore the initial permission.

**الأدلة / Evidence:** `sound.settings`, `shell.control-privacy`. [سجل الأدلة / Registry](../SOURCES.json).
