# `motion.pointer-enter` — Pointer Enter

**المحفّز والسلوك / Trigger and behavior.** عبور إلى منطقة مستطيلة مفعّلة قد يرسل `mouseEntered(with:)` عند اختيار الخيار المناسب. / Crossing into an active rectangular tracking area can deliver `mouseEntered(with:)` when configured.

**سيناريو الرصد / Observation fixture.** اعبر حدّ العرض وسجّل أول حدث وأول إطار متغيّر كلًا على حدة. / Record the first event and first changed frame separately.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.tracking`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-17 — Control microstates (partial)

- `g27-17.tracking`: Tracking has independently selected event types and activation scopes; visible-rectangle tracking and drag tracking are optional. Independent Linux candidate: Track active scope, current target and geometry revision separately. On invalidation clear hover and cursor override.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-bar-extras`: NSStatusItem supports fixed, square and content-driven variable width. isVisible can remain true while temporarily hidden for lack of space; manual removal and autosave persist visibility. Retain the returned status item or it is removed.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
