# `motion.selection` — Selection

**المحفّز والسلوك / Trigger and behavior.** يمكن رصد اختيار الصفوف من `selectedRowIndexes`؛ اللون المرئي ودالة الانتقال بيانات منفصلة. / Selected indexes are observable; presentation and transition function are separate.

**سيناريو الرصد / Observation fixture.** بدّل التحديد بلوحة المفاتيح ثم غيّر تركيز النافذة دون تغيير التحديد، وقارن النتائج. / Move selection, then change focus without changing indexes.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.table-selection`, `visual.appearance-modes`. [سجل الأدلة / Registry](../SOURCES.json).
