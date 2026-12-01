# `visual.font-weights` — Font Weights

**السلوك الموثّق / Documented behavior.** تُقدّم Apple خطوط SF وNY بصيغة variable font مع أحجام بصرية ديناميكية تسمح بالإقحام بين الأنماط حسب حجم النقطة، وتوصي بعدم تضمين خطوط النظام في التطبيق. / Apple provides SF and NY as variable fonts with dynamic optical sizes and advises against embedding system fonts.

**التحقق على البناء المرجعي / Reference fixture.** اختبر نصًا ثابتًا عند أوزان وأحجام مختلفة، مع تسجيل face وpoint size. / Use one string at different weights and sizes; log face and size.

**الأدلة / Evidence:** `visual.macos-fonts`, `visual.variable-fonts`, `visual.sf-symbols-scaling`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-07 — Typography, assets and scale (partial)

- `g27-07.emphasis`: Published emphasis weight depends on role; headline uses Bold normally and Heavy when emphasized, unlike regular body.

Independent Linux candidate: Map semantic emphasis per role, use actual font axis capability, never assume equal numeric weights imply equal visual density.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.typography`: Apple HIG gives macOS 13 pt default and 10 pt minimum text sizes, plus built-in text-style point sizes, line heights and emphasized weights. These are design references, not measurements of every stock app.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
