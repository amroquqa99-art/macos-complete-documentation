# `motion.dock-magnification` — Dock Magnification

**المحفّز والسلوك / Trigger and behavior.** عند تفعيل الإعداد يوسّع مرور المؤشر الأيقونات. دالة تأثير البلاطات المجاورة ليست مثبتة. / The preference magnifies icons under pointer movement; neighbor response is unmeasured.

**سيناريو الرصد / Observation fixture.** مرّر المؤشر بسرعة ثابتة ثم اعكسه وسجّل مركز وحجم كل أيقونة وفق بروتوكول Dock. / Traverse and reverse over the Dock and capture each tile’s center and scale.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `dock.geometry-controls`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-preferences`: Dock size, magnification, edge position (left/bottom/right), minimize effect, titlebar double-click action, minimize-to-app-icon, auto-hide, launch bounce, running indicators and suggested/recent apps are independent user preferences.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
