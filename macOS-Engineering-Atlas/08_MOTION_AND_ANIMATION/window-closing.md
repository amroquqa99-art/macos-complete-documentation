# `motion.window-closing` — Window Closing

**المحفّز والسلوك / Trigger and behavior.** يستخدم `orderOut` سياسة حركة AppKit؛ أمر الإغلاق قد يُرفض، فلا يُختزل إلى إخفاء السطح. / Ordering out has an animation policy; a close request can be denied and is not merely hiding.

**سيناريو الرصد / Observation fixture.** سجّل `orderOut` مستقلًا، ثم جرّب `performClose` مع رفضه وقبوله. / Separate order-out from close; compare accepted and denied requests.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.window-order-animation`, `windows.close-veto`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
