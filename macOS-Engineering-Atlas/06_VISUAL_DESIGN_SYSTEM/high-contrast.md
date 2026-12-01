# `visual.high-contrast` — High Contrast

**السلوك الموثّق / Documented scope.** Increase Contrast يغيّر تباين عناصر الواجهة، لا تباين الشاشة الفيزيائي. / The setting targets UI items, not the physical display’s contrast setting.

**التحقق على البناء المرجعي / Reference fixture.** اختبر حدود الزر والنص في Light وDark ولا تغيّر إعداد الشاشة بين العينات. / Hold display calibration fixed while comparing text and controls.

**الأدلة / Evidence:** `visual.display-settings`, `visual.color-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.color`: Apple advises using semantic dynamic colors rather than hard-coded sampled values; colors adapt to appearance, contrast and environmental context, and can vary across releases and color profiles.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
