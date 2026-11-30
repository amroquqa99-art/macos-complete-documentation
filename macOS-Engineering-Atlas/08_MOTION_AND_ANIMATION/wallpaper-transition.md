# `motion.wallpaper-transition` — Wallpaper Transition

**المحفّز والسلوك / Trigger and behavior.** تختلف ديناميكية وقت اليوم عن حركة aerial مع القفل والفتح وعن Shuffle. لا تُفترض آلية انتقال مشتركة. / Time-of-day, aerial lock/unlock and Shuffle are distinct modes with unknown shared timing.

**سيناريو الرصد / Observation fixture.** اختر نوعًا واحدًا في كل تجربة وسجّل الطابع الزمني وحالة القفل وإعداد العرض. / Capture one policy at a time and record the trigger context.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.wallpaper-kinds`. [سجل الأدلة / Registry](../SOURCES.json).
