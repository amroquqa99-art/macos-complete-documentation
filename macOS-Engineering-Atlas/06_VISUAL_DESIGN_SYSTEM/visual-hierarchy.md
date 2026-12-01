# `visual.visual-hierarchy` — Visual Hierarchy

**السلوك الموثّق / Documented scope.** الترتيب والمحاذاة والتمييز بين المحتوى والتحكم تبرز الأولويات. يوصى بالبدء من جهة القراءة وليس اليسار دائمًا. / Hierarchy can use reading order, alignment and content/control separation; leading is not always left.

**التحقق على البناء المرجعي / Reference fixture.** راجِع ترتيب القراءة والتركيز بصريًا ودلاليًا مع نسختي اللغة. / Compare visual and accessibility reading orders in both languages.

**الأدلة / Evidence:** `visual.layout-adaptivity`, `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.web-scanner-limit`: Visual Regression Scanner captures Playwright-rendered web pages from sitemaps and performs pixel diffs; it is not a native macOS or GNOME desktop screenshot harness.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
