# `visual.sf-symbols` — SF Symbols

**السلوك الموثّق / Documented scope.** مكتبة Apple توثق تسعة أوزان وثلاثة مقاييس ومحاذاة مع النص. دعم الرمز يتغير حسب الإصدار؛ التوفر لا يمنح ترخيص توزيع. / Apple documents nine weights, three scales and text alignment. Individual availability varies; it does not grant redistribution rights.

**التحقق على البناء المرجعي / Reference fixture.** اختبر أسماء مختارة على الإصدار المرجعي والبديل عند عدم توفر رمز؛ افحص RTL. / Check selected names on the target version and verify fallback and RTL.

**الأدلة / Evidence:** `visual.symbol-catalog`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-07 — Typography, assets and scale (partial)

- `g27-07.lucide-license`: Lucide license page specifies ISC and identifies Feather-derived icons subject to MIT notices; it is a candidate independent glyph source, not SF Symbols equivalence.

Independent Linux candidate: Map semantic concepts to licensed independent glyphs; do not bundle Apple assets. Lucide candidate requires ISC and applicable Feather MIT notices; validate direction, optical weight, baseline and missing glyphs.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.catalog-index`: The external catalog is useful for discovering Apple HIG component, foundation, pattern and technology names, but each entry must be verified against current Apple primary sources.
- `g27-18.catalog-license`: The catalog README badges claim MIT code and CC BY 4.0 docs, while LICENSE names ORA 2.3 and NOTICE names ORA 1.0. Do not ingest, train on, mirror or reuse the repository until its maintainer resolves the conflicting terms.
- `g27-18.sf-symbols-version`: Apple's What's New page lists SF Symbols 8 beta (June 8, 2026), while the current Design Resources page labels its download SF Symbols 27. Preserve both labels and verify the downloaded app/package metadata before assigning a single version.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
