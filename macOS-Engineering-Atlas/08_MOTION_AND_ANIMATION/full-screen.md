# `motion.full-screen` — Full Screen

**المحفّز والسلوك / Trigger and behavior.** تُطلب حالة Full Screen لنافذة مدعومة وتظهر في Spaces bar. لا توثّق المصادر مسار التمدد الزمني. / A supported window enters Full Screen and is represented in Spaces; no frame trajectory is published here.

**سيناريو الرصد / Observation fixture.** سجّل بدء الحركة وتبدّل Space وظهور القائمة والحالة النهائية عند الدخول والخروج. / Capture enter/exit, Space selection and bar state separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `windows.full-screen-controls`. [سجل الأدلة / Registry](../SOURCES.json).
