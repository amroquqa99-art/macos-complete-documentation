# `visual.line-heights` — Line Heights

**السلوك الموثّق / Documented scope.** `NSLayoutManager.defaultLineHeight(for:)` يعتمد على الخط وقد يختلف بسلوك typesetter؛ لا يساوي بالضرورة ارتفاع حدود الحروف. / Default line height depends on font and typesetter behavior, distinct from glyph bounds.

**التحقق على البناء المرجعي / Reference fixture.** سجّل baseline-to-baseline لنص عربي/إنجليزي ومقارنة API؛ اذكر الخط والمقياس. / Record baseline intervals and API output for mixed-script text with font and scale metadata.

**الأدلة / Evidence:** `visual.line-height-api`, `visual.font-metrics`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-07 — Typography, assets and scale (partial)

- `g27-07.leading`: Published macOS text-style line heights vary by role; body uses 16 pt for 13 pt text. Do not apply a global line-height multiplier.

Independent Linux candidate: Retain distinct ascent, descent, baseline and line box; enlarge for mixed script when needed. Published leading is not measured stock UI line spacing.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.typography`: Apple HIG gives macOS 13 pt default and 10 pt minimum text sizes, plus built-in text-style point sizes, line heights and emphasized weights. These are design references, not measurements of every stock app.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
