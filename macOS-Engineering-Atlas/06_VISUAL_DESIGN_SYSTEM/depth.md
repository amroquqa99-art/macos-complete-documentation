# `visual.depth` — Depth

**السلوك الموثّق / Documented scope.** المواد تساعد على فصل المقدمة والخلفية وإظهار البنية. ذلك لا يثبت ترتيبًا عامًا لمستويات WindowServer. / Material layering distinguishes foreground and background but does not expose compositor stack levels.

**التحقق على البناء المرجعي / Reference fixture.** افحص UIKit/AppKit/SwiftUI ضمن منصتها كل على حدة، وقِس التداخل في مثال macOS محدد. / Keep examples platform-scoped and observe overlap in a named macOS fixture.

**الأدلة / Evidence:** `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
