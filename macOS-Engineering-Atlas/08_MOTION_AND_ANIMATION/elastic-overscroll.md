# `motion.elastic-overscroll` — Elastic Overscroll

**المحفّز والسلوك / Trigger and behavior.** يدعم `NSScrollView` تجاوز الحدود مرنًا؛ `automatic` يتأثر بمحتوى وأشرطة التمرير. هذا ليس قياس spring. / AppKit supports elastic scrolling past bounds; automatic eligibility is conditional, not a measured spring.

**سيناريو الرصد / Observation fixture.** قارن محتوى أقصر وأطول من العرض مع وضع elasticity مختلف، وقيّد الرصد بمحور واحد. / Compare short/long content and elasticity modes on one axis.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.scroll-elasticity`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-04 — Rendering and motion contracts (partial)

- `g27-04.horizontal-auto`: AppKit automatic horizontal elasticity permits out-of-bounds scrolling when document width exceeds view width, or the vertical scroller is hidden and horizontal scroller visible. API semantics are not measured scroll physics.

Independent candidate: Use separate horizontal and vertical eligibility, bounded visual offset separate from logical scroll position, explicit cancellation and nested ownership. No Apple spring constants.

[Calibration and rendering handoff](../G27_04_VISUAL_MOTION_RENDERING_CONTRACTS.md). Reference measurements remain UNKNOWN.
