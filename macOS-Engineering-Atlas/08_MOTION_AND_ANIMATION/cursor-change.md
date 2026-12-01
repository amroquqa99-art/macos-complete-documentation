# `motion.cursor-change` — Cursor Change

**المحفّز والسلوك / Trigger and behavior.** يمكن أن ترسل منطقة AppKit تحديث مؤشر؛ تظهر خيارات إتاحة الحجم واللون. المؤشر ليس caret النص. / Tracking can issue cursor updates; pointer appearance is independent of insertion caret behavior.

**سيناريو الرصد / Observation fixture.** اعبر حدود نص وعرض قابل للسحب، وبدّل خيار حجم دون تغيير شكل النافذة. / Capture semantic shape changes at view boundaries and one appearance toggle.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`, `shell.cursor-appearance`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-17 — Control microstates (partial)

- `g27-17.tracking`: Tracking has independently selected event types and activation scopes; visible-rectangle tracking and drag tracking are optional. Independent Linux candidate: Track active scope, current target and geometry revision separately. On invalidation clear hover and cursor override.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
