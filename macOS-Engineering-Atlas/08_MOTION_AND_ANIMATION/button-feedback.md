# `motion.button-feedback` — Button Feedback

**المحفّز والسلوك / Trigger and behavior.** توصي Apple بألا تكون الحركة وسيلة الحالة الوحيدة؛ يمكن لزر أن يميّز المظهر دون أن يبدأ انتقالًا بصريًا مقاسًا. / Apple advises against motion-only feedback. Button highlighting does not expose an animation duration.

**سيناريو الرصد / Observation fixture.** قارن pointer وkeyboard ومسار الإتاحة في نفس الزر؛ تأكد أن الاستجابة تُفهم عند إيقاف التأثير المتحرك. / Compare pointer and keyboard invocation, and preserve feedback without motion.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.highlight`, `motion.guidance`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-01 — Golden Gate experience contracts

- `g27.interactive-glass`: AppKit 27 offers optional small glass deformation on click for interactive controls, not every glass surface.

Independent implementation boundary: Optional glass response cannot change hit target or repeat the action. Preserve non-motion feedback. Duration, displacement, easing and interruption remain unmeasured.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.
