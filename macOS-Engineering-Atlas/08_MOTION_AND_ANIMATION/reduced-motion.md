# `motion.reduced-motion` — Reduced Motion

**المحفّز والسلوك / Trigger and behavior.** Reduce Motion يخفف حركة بعض الواجهات؛ إيقاف وميض caret وإيقاف تشغيل الصور السريعة إعدادان منفصلان. / The preference reduces some interface motion; nonblinking caret and animated image autoplay are distinct settings.

**سيناريو الرصد / Observation fixture.** ثبّت المهمة واختبر الإعداد تشغيلًا وإيقافًا؛ حافظ على نفس النتيجة الوظيفية وافحص الإشارات البديلة. / Check same task outcome and alternative cues while comparing trajectories.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.reduced`, `motion.guidance`. [سجل الأدلة / Registry](../SOURCES.json).

## L07 — Preference updates

AppKit exposes a Boolean preference and a change notification through NSWorkspace (`motion.l07-reduce`). The indexed Apple API documentation supports the notification name; this does not prescribe what every transition does on an active preference change. The independent Linux model settles immediately to the intended target when Reduce Motion becomes enabled, preserving functional outcome. This is a candidate policy, not a measured macOS behavior. A host adapter must observe the real accessibility setting where available; test initial state, changes mid-transition, and restoration of the preference. Do not force unrelated caret or animated-image preferences to change.

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
