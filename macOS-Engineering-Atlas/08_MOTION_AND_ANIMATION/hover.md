# `motion.hover` — Hover

**المحفّز والسلوك / Trigger and behavior.** المؤشر يتحرك داخل منطقة تتبّع مفعّلة؛ التتبّع وحده لا يعني ظهور tooltip أو حركة. / Pointer moves within an active tracking area; tracking alone does not guarantee a tooltip or animation.

**سيناريو الرصد / Observation fixture.** ابدأ والمؤشر خارج المنطقة؛ قارن الدخول ثم السكون مع الحركة المستمرة من داخلها. / Compare entry and stationary dwell with continuous in-region movement.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-17 — Control microstates (partial)

- `g27-17.tracking`: Tracking has independently selected event types and activation scopes; visible-rectangle tracking and drag tracking are optional. Independent Linux candidate: Track active scope, current target and geometry revision separately. On invalidation clear hover and cursor override.
- `g27-17.tooltip`: A tooltip can be registered for a region and its text obtained dynamically from the owner. Independent Linux candidate: Invalidate pending tooltip if target, owner or geometry changes; no invented dwell delay.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.
