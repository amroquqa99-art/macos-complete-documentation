# `motion.window-opening` — Window Opening

**المحفّز والسلوك / Trigger and behavior.** يختار AppKit حركة `orderFront` تلقائيًا حسب نوع النافذة ما لم يضبط `animationBehavior`، ويمكن تعطيلها. / AppKit chooses order-front animation by inferred window type; it can be disabled.

**سيناريو الرصد / Observation fixture.** قارن `default` و`none` على النافذة نفسها، وسجّل ترتيب الظهور والتركيز دون دمجهما. / Compare default/none on one window; track visibility and focus independently.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.window-order-animation`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
