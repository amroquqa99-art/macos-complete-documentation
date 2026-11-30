# `motion.focus-change` — Focus Change

**المحفّز والسلوك / Trigger and behavior.** تغيير نافذة key أو first responder مختلف عن تقديم الإطار. `focusRingType` لا يرسم الحلقة لمجرد ضبطه في عنصر مخصص. / Focus and stacking are separate; changing the focus-ring property does not itself draw a custom ring.

**سيناريو الرصد / Observation fixture.** تنقّل بـTab ثم غيّر النافذة وسجّل first responder وظهور الحلقة وزمنها. / Change responder and key window separately and capture feedback.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `visual.focus-ring-api`, `windows.focus-separation`. [سجل الأدلة / Registry](../SOURCES.json).
