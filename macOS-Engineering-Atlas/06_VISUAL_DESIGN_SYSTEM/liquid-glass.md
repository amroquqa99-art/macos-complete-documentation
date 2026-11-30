# `visual.liquid-glass` — Liquid Glass

**السلوك الموثّق / Documented scope.** `glassEffect` يطبق المادة خلف حدود العرض وتأثيرات على مقدمته، والافتراضي SwiftUI `regular` وCapsule. إعداد منزلق Liquid Glass في دليل Appearance موصوف لأيقونات التطبيقات؛ لا يحل محل اختيار متغير API. / The SwiftUI default is regular glass in a capsule. The Appearance slider is documented for app icons; do not equate it with the custom-view API variant.

**التحقق على البناء المرجعي / Reference fixture.** قارن regular وclear في عرض SwiftUI واحد بالخلفية نفسها وبدّل إعدادات الإتاحة منفردة. / Compare both variants using one SwiftUI fixture and an unchanged backdrop; change accessibility settings separately.

**الأدلة / Evidence:** `visual.material-usage`, `visual.glass-api`, `visual.appearance-modes`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Material behavior and composition

Scope: WWDC25 design intent, current public API and HIG, not a capture of 26B131. / مبادئ التصميم وعقود API لا قياس مرجعي.

| Concern | Evidence and implementation boundary |
|---|---|
| Size | Material appearance adapts as its geometry changes; small controls may change luminance polarity while larger navigation surfaces retain a more stable style. `visual.l07b-size-adaptation`, `visual.l07b-size-polarity` |
| Window focus | The described material recedes on loss of window focus; exact colors and thresholds are not given. `visual.l07b-focus` |
| Clear variant | A 35% dark overlay is conditional HIG advice for bright media, not default material opacity or an observed Mac parameter. `visual.l07b-clear-dimming` |
| Grouping | Container spacing affects shape interaction; a shared union identifier supports explicit grouping of compatible shapes. `visual.l07b-group-spacing`, `visual.l07b-union` |
| Transition | Identity is namespaced and separate from geometry. Distinguish matched geometry and materialization; no curve or duration is specified. `visual.l07b-transition-identity` |
| Budget | Group rendering where possible and limit effect count; no universal numerical resource budget is published. `visual.l07b-group-budget` |

Keep content and functional navigation separate, preserve independent input targets when material shapes merge, and use a legible non-glass fallback when a host cannot supply the backdrop. These are independent implementation decisions. See [measurement fixtures](../22_MEASUREMENTS/visual-system.md#l07b--material-fixtures-not-run).
