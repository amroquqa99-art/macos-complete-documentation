# `motion.gesture-driven-animation` — Gesture Driven Animation

**المحفّز والسلوك / Trigger and behavior.** تتيح APIs متابعة تقدم السحب وحدث النهاية أو الإلغاء. لا تقيس العتبات الداخلية لإيماءات النظام. / Public APIs describe drag updates and gesture phases, not shell thresholds.

**سيناريو الرصد / Observation fixture.** قارن سحبًا بطيئًا وإفلاتًا وإلغاءً، ودوّن أي حركة تستمر بعد زوال القبضة. / Compare slow drag, release and cancellation, noting any post-input settling.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.drag-gesture`, `motion.gesture-phase`. [سجل الأدلة / Registry](../SOURCES.json).
