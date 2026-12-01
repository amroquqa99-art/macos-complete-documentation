# `visual.sf-symbols` — SF Symbols

**السلوك الموثّق / Documented scope.** مكتبة Apple توثق تسعة أوزان وثلاثة مقاييس ومحاذاة مع النص. دعم الرمز يتغير حسب الإصدار؛ التوفر لا يمنح ترخيص توزيع. / Apple documents nine weights, three scales and text alignment. Individual availability varies; it does not grant redistribution rights.

**التحقق على البناء المرجعي / Reference fixture.** اختبر أسماء مختارة على الإصدار المرجعي والبديل عند عدم توفر رمز؛ افحص RTL. / Check selected names on the target version and verify fallback and RTL.

**الأدلة / Evidence:** `visual.symbol-catalog`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-07 — Typography, assets and scale (partial)

- `g27-07.lucide-license`: Lucide license page specifies ISC and identifies Feather-derived icons subject to MIT notices; it is a candidate independent glyph source, not SF Symbols equivalence.

Independent Linux candidate: Map semantic concepts to licensed independent glyphs; do not bundle Apple assets. Lucide candidate requires ISC and applicable Feather MIT notices; validate direction, optical weight, baseline and missing glyphs.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.
