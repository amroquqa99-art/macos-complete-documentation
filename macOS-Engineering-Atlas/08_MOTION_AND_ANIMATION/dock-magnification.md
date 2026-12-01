# `motion.dock-magnification` — Dock Magnification

**المحفّز والسلوك / Trigger and behavior.** عند تفعيل الإعداد يوسّع مرور المؤشر الأيقونات. دالة تأثير البلاطات المجاورة ليست مثبتة. / The preference magnifies icons under pointer movement; neighbor response is unmeasured.

**سيناريو الرصد / Observation fixture.** مرّر المؤشر بسرعة ثابتة ثم اعكسه وسجّل مركز وحجم كل أيقونة وفق بروتوكول Dock. / Traverse and reverse over the Dock and capture each tile’s center and scale.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `dock.geometry-controls`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
