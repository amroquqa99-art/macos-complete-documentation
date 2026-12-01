# `motion.pressed-state` — Pressed State

**المحفّز والسلوك / Trigger and behavior.** يصف `isHighlighted` مظهر الخلية؛ `NSButtonCell` تطبق سلوك تمييز خاصًا. لا يثبت التمييز تنفيذ الأمر. / AppKit button-cell highlighting is presentation; it does not establish action dispatch.

**سيناريو الرصد / Observation fixture.** اضغط وحرّر فوق الزر ثم اسحب للخارج قبل التحرير، وسجّل الحالة والفعل مستقلين. / Compare release inside and outside; log highlight separately from action.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.highlight`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-17 — Control microstates (partial)

- `g27-17.release`: The documented ordinary control release outside its bounds does not send an action; continuous controls have separate semantics. Independent Linux candidate: Arm one target on press, permit reversible highlight, cancel outside release; revalidate action before dispatch.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
