# `motion.mission-control` — Mission Control

**المحفّز والسلوك / Trigger and behavior.** المدخل يعرض نظرة عامة ومصغرات Spaces؛ يختلف نطاقه عند الدخول من شاشة ثانية. / Overview reveals windows and space thumbnails; secondary-display scope can differ.

**سيناريو الرصد / Observation fixture.** سجّل أول إطار ظاهر وآخر مستقر عند الدخول والخروج وحاول الإلغاء وسط الانتقال. / Capture overview entry/exit and attempt reversal mid-transition.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.mission-control-entry-scope`. [سجل الأدلة / Registry](../SOURCES.json).
