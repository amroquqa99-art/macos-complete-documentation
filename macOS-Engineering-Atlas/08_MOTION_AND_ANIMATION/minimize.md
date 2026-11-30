# `motion.minimize` — Minimize

**المحفّز والسلوك / Trigger and behavior.** الأمر ينقل تمثيل النافذة إلى منطقة في Dock أو أيقونة التطبيق وفق الإعداد وتتحدد الحركة باختيار منفصل. / The Dock destination and visual effect are independently configurable.

**سيناريو الرصد / Observation fixture.** قارن الوجهتين بنفس التأثير؛ جرّب الاستعادة أثناء الحركة كرصد للحالة. / Compare both destinations and attempt restore mid-transition as exploratory work.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `dock.presentation`, `windows.commands`. [سجل الأدلة / Registry](../SOURCES.json).
