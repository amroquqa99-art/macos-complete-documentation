# `motion.widget-transition` — Widget Transition

**المحفّز والسلوك / Trigger and behavior.** دليل Apple يثبت الإضافة والسحب وتغيير الترتيب، دون وصف منحنى الحركة أو إلغاء الالتقاط. / Apple documents placement and drag operations, not motion curves or interruption policy.

**سيناريو الرصد / Observation fixture.** أضف Widget واضبطه وأعد ترتيبه بكل وجهة؛ ابدأ السحب ثم ألغِ قبل الإسقاط في حالة منفصلة. / Capture add/reorder per host and perform a separate canceled drag.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.widget-placements`. [سجل الأدلة / Registry](../SOURCES.json).
