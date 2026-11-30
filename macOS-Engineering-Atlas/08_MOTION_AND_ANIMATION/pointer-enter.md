# `motion.pointer-enter` — Pointer Enter

**المحفّز والسلوك / Trigger and behavior.** عبور إلى منطقة مستطيلة مفعّلة قد يرسل `mouseEntered(with:)` عند اختيار الخيار المناسب. / Crossing into an active rectangular tracking area can deliver `mouseEntered(with:)` when configured.

**سيناريو الرصد / Observation fixture.** اعبر حدّ العرض وسجّل أول حدث وأول إطار متغيّر كلًا على حدة. / Record the first event and first changed frame separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`. [سجل الأدلة / Registry](../SOURCES.json).
