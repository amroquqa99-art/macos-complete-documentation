# `motion.pointer-leave` — Pointer Leave

**المحفّز والسلوك / Trigger and behavior.** الخروج من منطقة التتبّع يمكنه إرسال `mouseExited(with:)`؛ اختفاء العرض نفسه حالة أخرى. / Leaving can deliver `mouseExited(with:)`; removing the view is a separate event path.

**سيناريو الرصد / Observation fixture.** قارن الخروج أثناء hover مع إزالة العرض من النافذة تحت مؤشر ثابت. / Compare physical exit with view removal beneath a stationary pointer.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`. [سجل الأدلة / Registry](../SOURCES.json).
