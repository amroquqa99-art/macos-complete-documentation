# `motion.scroll-physics` — Scroll Physics

**المحفّز والسلوك / Trigger and behavior.** يفصل AppKit `phase` للإيماءة عن `momentumPhase` لأحداث التمرير. لا يوفر العقد معامل احتكاك. / Separate user gesture phase and momentum; no decay constant is exposed here.

**سيناريو الرصد / Observation fixture.** سجّل delta والوقت والمرحلة لكل حدث ثم قارن بالإزاحة المصوّرة، تحت Trackpad وMagic Mouse. / Log timestamp/delta/phase and compare captured offsets on each input type.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.gesture-phase`, `motion.scroll-momentum`. [سجل الأدلة / Registry](../SOURCES.json).
