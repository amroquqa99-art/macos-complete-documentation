# `motion.dock-magnification` — Dock Magnification

**المحفّز والسلوك / Trigger and behavior.** عند تفعيل الإعداد يوسّع مرور المؤشر الأيقونات. دالة تأثير البلاطات المجاورة ليست مثبتة. / The preference magnifies icons under pointer movement; neighbor response is unmeasured.

**سيناريو الرصد / Observation fixture.** مرّر المؤشر بسرعة ثابتة ثم اعكسه وسجّل مركز وحجم كل أيقونة وفق بروتوكول Dock. / Traverse and reverse over the Dock and capture each tile’s center and scale.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `dock.geometry-controls`. [سجل الأدلة / Registry](../SOURCES.json).
