# `motion.menu-expansion` — Menu Expansion

**المحفّز والسلوك / Trigger and behavior.** `menuWillOpen` إشعار قبل الفتح؛ Apple تمنع تعديل بنية القائمة في هذا الاستدعاء. لا يحدّد أول إطار ظاهر. / The callback precedes opening and is not the first rendered frame; don't mutate menu structure there.

**سيناريو الرصد / Observation fixture.** سجّل توقيت الاستدعاء وظهور القائمة ثم افتح قائمة فرعية قرب الحافة. / Log callback vs first visible frame and test a nested menu at an edge.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.menu-opening`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-validation-lifecycle`: NSMenuDelegate receives menuNeedsUpdate before display; item validation follows. Menu open/close, highlight and key-equivalent events are separate; slow menus can update incrementally. Revalidate the command target before dispatch.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
