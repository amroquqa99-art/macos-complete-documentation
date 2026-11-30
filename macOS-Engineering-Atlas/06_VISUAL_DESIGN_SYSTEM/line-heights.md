# `visual.line-heights` — Line Heights

**السلوك الموثّق / Documented scope.** `NSLayoutManager.defaultLineHeight(for:)` يعتمد على الخط وقد يختلف بسلوك typesetter؛ لا يساوي بالضرورة ارتفاع حدود الحروف. / Default line height depends on font and typesetter behavior, distinct from glyph bounds.

**التحقق على البناء المرجعي / Reference fixture.** سجّل baseline-to-baseline لنص عربي/إنجليزي ومقارنة API؛ اذكر الخط والمقياس. / Record baseline intervals and API output for mixed-script text with font and scale metadata.

**الأدلة / Evidence:** `visual.line-height-api`, `visual.font-metrics`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
