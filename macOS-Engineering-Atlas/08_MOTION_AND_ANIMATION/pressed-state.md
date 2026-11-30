# `motion.pressed-state` — Pressed State

**المحفّز والسلوك / Trigger and behavior.** يصف `isHighlighted` مظهر الخلية؛ `NSButtonCell` تطبق سلوك تمييز خاصًا. لا يثبت التمييز تنفيذ الأمر. / AppKit button-cell highlighting is presentation; it does not establish action dispatch.

**سيناريو الرصد / Observation fixture.** اضغط وحرّر فوق الزر ثم اسحب للخارج قبل التحرير، وسجّل الحالة والفعل مستقلين. / Compare release inside and outside; log highlight separately from action.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.highlight`. [سجل الأدلة / Registry](../SOURCES.json).
