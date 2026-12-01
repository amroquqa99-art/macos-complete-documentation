# `visual.dark-appearance` — Dark Appearance

**السلوك الموثّق / Documented scope.** Dark يغيّر مظهر النوافذ وعناصر التحكم؛ توصي Apple باختبار المقروئية مع Contrast وTransparency كلًا على حدة ومعًا. / Dark appearance is a selectable palette; Apple recommends testing both accessibility settings separately and together.

**التحقق على البناء المرجعي / Reference fixture.** قارن خلفيات فاتحة وداكنة في تطبيق يدعم المظهر وتحقق من التباين الفعلي. / Compare legibility on matching content across appearances.

**الأدلة / Evidence:** `visual.appearance-modes`, `visual.dark-legibility`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.color`: Apple advises using semantic dynamic colors rather than hard-coded sampled values; colors adapt to appearance, contrast and environmental context, and can vary across releases and color profiles.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
