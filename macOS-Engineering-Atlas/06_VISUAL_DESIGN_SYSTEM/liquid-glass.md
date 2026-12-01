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

## G27-01 — Golden Gate experience contracts

- `g27.diffusion`: The 27-family design increases diffusion for visually complex backgrounds and adds edge darkening and stronger specular highlights.
- `g27.preference`: The 27-family material preference spans clearer to tinted appearances; accessibility preferences can change material rendering. Exact slider transfer and per-surface scope remain unmeasured.

Independent implementation boundary: Do not reduce glass to one opacity/blur CSS rule. Candidate pipeline: bounded backdrop sample → diffusion → tint → edge/specular treatment → legible foreground; preserve focus and hit targets separately. Earlier appearance guidance about icon-specific settings is not a universal custom-view API contract. Measure each actual surface and preference combination before assigning values.

[Experience work plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.

## G27-18 — Visual reference and measurement

- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.
- `g27-18.catalog-index`: The external catalog is useful for discovering Apple HIG component, foundation, pattern and technology names, but each entry must be verified against current Apple primary sources.
- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.
- `g27-19.sidebar-background-extension`: Sidebars can float in the Liquid Glass layer while visually rich content extends underneath. NSBackgroundExtensionView can extend content beyond safe areas under titlebar/sidebar/inspector and modifies edge content to fill the container.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
