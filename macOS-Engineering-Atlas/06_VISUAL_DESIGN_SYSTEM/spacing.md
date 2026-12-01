# `visual.spacing` — Spacing

**السلوك الموثّق / Documented scope.** توصي Apple باستخدام الهوامش والدلائل الآمنة كما يوفرها النظام؛ تباعد كل مكوّن يحتاج مصدرًا محددًا. / Use applicable layout guides and margins; no universal spacing scale is established.

**التحقق على البناء المرجعي / Reference fixture.** سجّل الفواصل عند تغيير عرض النافذة واللغة؛ ميّز الهوامش عن المسافات بين العناصر. / Record gap and margin separately when width or language changes.

**الأدلة / Evidence:** `visual.layout-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.backing-scale`: AppKit exposes conversion between window points and backing pixels. backingScaleFactor is 2.0 for high-resolution scaled modes and 1.0 otherwise, but is not physical pixel density and should not drive layout calculations.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
