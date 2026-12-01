# `motion.progress` — Progress

**المحفّز والسلوك / Trigger and behavior.** المؤشر المحدد يعرض قدر الإنجاز. لا يعني تدرّج الرسم أن بيانات العمل تحرّكت بين القيم. / Determinate progress reports completion; interpolated display does not mean producer progress advanced.

**سيناريو الرصد / Observation fixture.** مرّر نقاط تقدم معروفة وتأكد من أن السلوك المساعد لا يدّعي قيمة أعلى من البيانات. / Use known progress increments and record rendered and accessible values separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.progress-kind`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-17 — Control microstates (partial)

- `g27-17.progress`: Design guidance distinguishes spinners and progress bars and cautions against distracting shape changes. Independent Linux candidate: Represent unknown completion explicitly, distinguish cancel requested from cancelled, stop animation when hidden.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.
