# `visual.typography` — Typography

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | خط النظام في macOS هو SF Pro؛ New York متاح لتطبيقات Mac Catalyst. يغطي هذا السجل أحجام النص وأدواره على macOS. / SF Pro is the macOS system font; this record covers macOS text sizes and roles. |
| 6–9 | appearance, geometry, materials, layers | توصي Apple بحجم نص افتراضي 13pt وأدنى 10pt على macOS. الخطوط النظامية تُقدَّم بصيvariable font مع أحجام بصرية ديناميكية تُقارِب بين الأنماط حسب حجم النقطة. / Apple's macOS guidance: 13 pt default, 10 pt minimum; system fonts are variable with dynamic optical sizes. |
| 10–14 | states, triggers, transitions, inputs, outputs | لا يعتمد macOS على Dynamic Type؛ لذلك لا يُقاس «تكبير النص» على أنه فئة حجم نظام. اختيار الحجم يبقى إعدادًا لكل عرض أو أداة. / macOS doesn't support Dynamic Type, so text-size classes are not a system size axis. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى الطباعة في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | أدوار الخط الديناميكية في AppKit: `controlContentFont(ofSize:)` و`labelFont(ofSize:)` و`menuFont(ofSize:)` و`menuBarFont(ofSize:)` و`messageFont(ofSize:)` و`paletteFont(ofSize:)` و`titleBarFont(ofSize:)` و`toolTipsFont(ofSize:)` و`userFont(ofSize:)` و`userFixedPitchFont(ofSize:)` و`systemFont(ofSize:)` و`boldSystemFont(ofSize:)`. / AppKit exposes the dynamic variants listed above. |
| 20–23 | edge cases, preferences, accessibility, variants | مقاييس `NSFont` المتاحة (`systemFontSize`، `labelFontSize`، `smallSystemFontSize`، `systemFontSizeForControlSize:`) آليات استعلام للقيم، لا كلمات لون أو رموزًا ثابتة. النص العربي المختلط يحتاج فحص fallback على البناء. / Metric factories query values; mixed-script fallback requires measurement. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: لا تُثبّت مقاسًا صريحًا لدور نظام؛ استدعِ مصنع الدور واترك الحجم للنظام. / Call role factories instead of hard-coding sizes. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` في تطبيق اختباري: اطبع `NSFont.systemFontSize` و`labelFontSize` و`smallSystemFontSize` وقيم `systemFontSizeForControlSize:` لثلاثة أحجام تحكّم، وسجّل مقاس النقطة الناتج لكل دور. تحقق من fallback مقطع عربي/لاتيني. / Print role factory outputs in a test app and record the resolved point sizes per role. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لأحجام Apple الموصى بها وأسماء واجهات الأدوار. قيم التشغيل الفعلية على `26B131` غير مقيسة. / Recommended sizes and role APIs are sourced; runtime values are unmeasured. |

**الأدلة / Evidence:** `visual.macos-fonts`, `visual.macos-text-size`, `visual.font-variants`, `visual.font-metrics`, `visual.variable-fonts`, `visual.dynamic-type-scope`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-07 — Typography, assets and scale (partial)

- `g27-07.inter-license`: Inter is distributed under OFL 1.1 with a reserved font name; exact release notices must accompany redistribution.
- `g27-07.noto-license`: Noto Arabic project declares OFL 1.1; verify exact selected font artifact and notices.
- `g27-07.style-table`: Apple publishes 11 macOS text styles with size, weight, leading and emphasis; these are design specifications, not sampled stock-shell metrics.

Independent Linux candidate: Map roles to measured metrics rather than copying names. Inter and Noto Sans Arabic are candidate licensed substitutes, not identical to SF. Separate text-size preference from display scale; macOS HIG does not identify Dynamic Type as a Mac system feature.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.typography`: Apple HIG gives macOS 13 pt default and 10 pt minimum text sizes, plus built-in text-style point sizes, line heights and emphasized weights. These are design references, not measurements of every stock app.
- `g27-18.catalog-index`: The external catalog is useful for discovering Apple HIG component, foundation, pattern and technology names, but each entry must be verified against current Apple primary sources.
- `g27-18.catalog-license`: The catalog README badges claim MIT code and CC BY 4.0 docs, while LICENSE names ORA 2.3 and NOTICE names ORA 1.0. Do not ingest, train on, mirror or reuse the repository until its maintainer resolves the conflicting terms.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.siri-ai-language-matrix`: Apple Intelligence lists 15 supported languages; Siri AI beta starts with English, French, Japanese, Korean, Portuguese and Spanish. Arabic is absent from both published lists; keep Arabic UI localization separate from Siri AI capability.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
