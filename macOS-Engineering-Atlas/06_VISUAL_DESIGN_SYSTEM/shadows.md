# `visual.shadows` — Shadows

**السلوك الموثّق / Documented scope.** ظل الأيقونات جزء من تأثيرات طبقاتها؛ ظل النافذة له عقد AppKit منفصل. لا تنقل قيمًا من أحدهما إلى الآخر. / Icon effects and window shadow behavior are separate. Do not import a numeric kernel from either.

**التحقق على البناء المرجعي / Reference fixture.** التقط الأيقونة والنافذة كعينتين مختلفتين، مع ثبات الخلفية ومقياس العرض. / Use different fixtures for icon and window shadows with fixed backgrounds and scale.

**الأدلة / Evidence:** `visual.app-icon-layers`, `windows.shadow-toggle`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Adaptive material shadow

`visual.l07b-shadow-context` describes a background-dependent glass shadow, distinct from window and icon shadows. Compare the same glass control over text and a uniform light patch; keep geometry, scale, color profile and focus fixed. Record composite shadow differences and not an inferred internal alpha or kernel. Repeat at different sizes as a separate exploratory fixture.

## G27-18 — Visual reference and measurement

- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
