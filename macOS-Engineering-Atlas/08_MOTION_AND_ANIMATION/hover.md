# `motion.hover` — Hover

**المحفّز والسلوك / Trigger and behavior.** المؤشر يتحرك داخل منطقة تتبّع مفعّلة؛ التتبّع وحده لا يعني ظهور tooltip أو حركة. / Pointer moves within an active tracking area; tracking alone does not guarantee a tooltip or animation.

**سيناريو الرصد / Observation fixture.** ابدأ والمؤشر خارج المنطقة؛ قارن الدخول ثم السكون مع الحركة المستمرة من داخلها. / Compare entry and stationary dwell with continuous in-region movement.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`. [سجل الأدلة / Registry](../SOURCES.json).
