# `motion.app-launch-bounce` — App Launch Bounce

**المحفّز والسلوك / Trigger and behavior.** الإعداد يجعل الأيقونة ترتد عند فتح التطبيق. الارتداد ليس ساعة إطلاق أو دليلًا على ظهور النافذة. / Launch animation can bounce the icon; bounce is not a readiness signal.

**سيناريو الرصد / Observation fixture.** قارن إطلاقًا بعد Quit مع إعادة فتح تطبيق قائم، وسجّل بداية الحركة وظهور النافذة مستقلين. / Separate cold launch, active app invocation and window appearance.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `dock.presentation`. [سجل الأدلة / Registry](../SOURCES.json).
