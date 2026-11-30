# `motion.loading` — Loading

**المحفّز والسلوك / Trigger and behavior.** المؤشر غير المحدد يعني أن التطبيق مشغول، دون نسبة منجزة. / Indeterminate progress signals busyness rather than a completion fraction.

**سيناريو الرصد / Observation fixture.** أخّر مهمة اختبار عمدًا، واختر إتمامًا أو إلغاءً منفصلين، وسجّل متى يتوقف المؤشر. / Use a controlled wait; compare completion and cancellation feedback separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.progress-kind`. [سجل الأدلة / Registry](../SOURCES.json).
