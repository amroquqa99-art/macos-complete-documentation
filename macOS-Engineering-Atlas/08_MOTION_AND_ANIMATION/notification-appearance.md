# `motion.notification-appearance` — Notification Appearance

**المحفّز والسلوك / Trigger and behavior.** اطلب إشعارًا تجريبيًا وافصل ظهور الـbanner عن وجوده في المركز. فتح وإغلاق المركز من أمثلة نطاق الحركة القابلة للتخصيص. / Banner and retained notification are distinct. Apple cites Notification Center open/close among examples of configurable motion.

**سيناريو الرصد / Observation fixture.** قارن التنبيه والمركز مع نفس Focus ثم كرّر مع Reduce Motion؛ لا تخلط وجود الإشعار وفناء الحركة. / Keep Focus fixed and isolate banner, center and reduced-motion effects.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `shell.notification-actions`, `motion.reduced`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.notification-center-gestures-stacks`: Open Notification Center by clicking date/time or swiping left with two fingers from the trackpad's right edge; close by clicking desktop/date or swiping right. Notifications group into app stacks with expand/collapse, inline actions and clear.
- `g27-21.notification-presentation`: Foreground app presentation is selected by UNUserNotificationCenterDelegate. Options include banner, list, badge and sound; the alert presentation option is deprecated—use banner and list.
- `g27-21.live-activities-mac-future`: Mac can mirror Live Activities from a nearby iPhone; creating Live Activities for Mac apps requires macOS 27.3 or later. This is outside the inherited macOS 27.2.1 / 26B131 baseline and must be a deferred version-gated feature.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
