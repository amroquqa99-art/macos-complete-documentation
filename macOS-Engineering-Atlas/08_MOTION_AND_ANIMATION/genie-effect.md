# `motion.genie-effect` — Genie Effect

**المحفّز والسلوك / Trigger and behavior.** Apple تسمي Genie كخيار payload وتصف اختيار حركة للتصغير في دليل الإصدار 27. مسار التشوّه في `26B131` غير مقاس. / Apple names Genie in the Dock payload and documents selectable minimize animation; build-specific deformation is unmeasured.

**سيناريو الرصد / Observation fixture.** قارن شبكة مرئية داخل النافذة على الجهات الثلاث لـDock وسجّل مسار كل حافة. / Track window edges and interior marks across supported Dock orientations.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.dock-effect-names`, `dock.presentation`. [سجل الأدلة / Registry](../SOURCES.json).
