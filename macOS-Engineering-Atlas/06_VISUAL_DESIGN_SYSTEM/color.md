# `visual.color` — Color

**السلوك الموثّق / Documented scope.** اختبر ألوان الواجهة في Light وDark وIncrease Contrast. حافظ على الفرق بين القيم الاسمية للون واللون المركّب فوق خلفية. / Test colors across light, dark and increased-contrast contexts. Distinguish a color definition from composited pixels.

**التحقق على البناء المرجعي / Reference fixture.** قارن زرًا ونصًا فوق خلفيتين؛ لا تستنتج لونًا خامًا من لقطة مركّبة. / Compare a button and a label on two backgrounds without treating rendered pixels as raw values.

**الأدلة / Evidence:** `visual.color-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.color`: Apple advises using semantic dynamic colors rather than hard-coded sampled values; colors adapt to appearance, contrast and environmental context, and can vary across releases and color profiles.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
