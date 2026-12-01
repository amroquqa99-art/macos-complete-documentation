# `visual.semantic-colors` — Semantic Colors

**السلوك الموثّق / Documented scope.** `NSColor.labelColor` دور للنص الأساسي. استخدم اسم الدور مفتاحًا ثابتًا بدل Hex ثابت. / `NSColor.labelColor` denotes primary label text. Keep the role stable while its resolved color can vary.

**التحقق على البناء المرجعي / Reference fixture.** سجّل اللون المحلول ومساحة اللون لكل مظهر؛ افصل درجات الأدوار الثانوية. / Record resolved values and color space by appearance; catalog secondary roles separately.

**الأدلة / Evidence:** `visual.semantic-label`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.color`: Apple advises using semantic dynamic colors rather than hard-coded sampled values; colors adapt to appearance, contrast and environmental context, and can vary across releases and color profiles.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
