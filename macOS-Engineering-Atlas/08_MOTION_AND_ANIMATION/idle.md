# `motion.idle` — Idle

**المحفّز والسلوك / Trigger and behavior.** يمكن بدء Screen Saver بعد خمول بينما الشاشة ما زالت تعمل. لا يثبت ذلك قفل الجلسة أو إطفاء الشاشة. / Idle saver entry does not imply locking or display power-off.

**سيناريو الرصد / Observation fixture.** ثبّت المدد وأجرِ دورة خمول ثم أوقفها بالإدخال، وسجّل الوقت والمصادقة منفصلين. / Log the idle threshold, first rendered frame and wake response separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.saver-lifecycle`. [سجل الأدلة / Registry](../SOURCES.json).
