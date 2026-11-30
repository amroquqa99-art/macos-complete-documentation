# `motion.notification-appearance` — Notification Appearance

**المحفّز والسلوك / Trigger and behavior.** اطلب إشعارًا تجريبيًا وافصل ظهور الـbanner عن وجوده في المركز. فتح وإغلاق المركز من أمثلة نطاق الحركة القابلة للتخصيص. / Banner and retained notification are distinct. Apple cites Notification Center open/close among examples of configurable motion.

**سيناريو الرصد / Observation fixture.** قارن التنبيه والمركز مع نفس Focus ثم كرّر مع Reduce Motion؛ لا تخلط وجود الإشعار وفناء الحركة. / Keep Focus fixed and isolate banner, center and reduced-motion effects.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.notification-actions`, `motion.reduced`. [سجل الأدلة / Registry](../SOURCES.json).
