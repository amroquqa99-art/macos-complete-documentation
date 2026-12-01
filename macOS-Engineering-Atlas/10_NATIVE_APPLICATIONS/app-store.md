# `app.app-store` — App Store

**السلوك الموثّق / Documented scope.** يتيح العثور على التطبيقات وتثبيتها وتحديثها. / Finds, installs and updates Mac apps.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** قارن نتائج البحث مع حالة توفر التنزيل دون إجراء شراء. / Compare search and download availability without purchases.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.app-store`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.icon-extraction`: A third-party repository reports 49 extracted .icon packages and three preview PNGs. It warns reconstructed packages may differ from original Icon Composer source; use as a link-only visual lead, not an exact source asset.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
