# `motion.drag-and-drop` — Drag and Drop

**المحفّز والسلوك / Trigger and behavior.** تستقبل الوجهة المسجّلة أحداث دخول وتحديث وخروج وإسقاط وفق النوع المقبول. التظليل لا يسجّل نجاحًا. / A registered destination can receive enter/update/exit and drop callbacks. Preview highlight is not commit.

**سيناريو الرصد / Observation fixture.** قارن إسقاطًا مقبولًا وآخر مرفوضًا، ثم اخرج دون إسقاط؛ افحص أي تغيير للبيانات. / Compare valid drop, invalid drop and exit without drop.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.drag-destination`. [سجل الأدلة / Registry](../SOURCES.json).
