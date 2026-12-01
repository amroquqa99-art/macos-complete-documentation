# `shell.desktop` — Desktop

**Contract / العقد.** سطح عمل يعرض الخلفية وعناصر سطح المكتب والودجات المدعومة. يمكن إزاحة النوافذ لإظهار المحتوى عبر Mission Control؛ إعداد نقر الخلفية يمكن تخصيصه للعمل فقط في Stage Manager. / Work surface for wallpaper, desktop items and supported widgets; window displacement exposes it without closing those windows.

**Boundaries / الحدود.** افصل إظهار سطح المكتب عن حذف نافذة أو تبديل Space. اختر إعداد نقر الخلفية قبل اختبار النتيجة وسجّل سياق Stage Manager. / Treat reveal, window lifetime and Space identity as separate; record the wallpaper-click configuration.

**Evidence and acceptance / الدليل والقبول.** `shell.desktop-reveal`, `apple.shell.desktop`. `SHELL-06`: ضع نافذة فوق Widget، وجرّب النقر في الوضعين ثم افحص هوية النافذة والسطح. / Switch the preference and check window identity and widget access. Displacement curve unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.notification-center-widgets`: Widgets appear below notification stacks; users can resize, remove and interact with them. Widgets are separate from notifications and may launch the corresponding app.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
