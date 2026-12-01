# `visual.vibrancy` — Vibrancy

**السلوك الموثّق / Documented scope.** توصي Apple بألوان vibrant الدلالية للنص فوق المواد. قِس المقروئية مع مواد وخلفيات متنوعة. / Use semantic vibrant colors above materials; distinguish foreground treatment from backdrop effect.

**التحقق على البناء المرجعي / Reference fixture.** قارِن النص نفسه فوق مادة وخلفية صلبة، مع زيادة التباين منفصلة. / Compare one label on material and solid backgrounds, then repeat with increased contrast.

**الأدلة / Evidence:** `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Foreground hierarchy

`visual.l07b-vibrancy-inheritance`: an AppKit custom view's opt-in is inherited by descendants, so a child cannot opt out of vibrancy enabled by an ancestor. Keep label semantics independent of background sampling and test a leaf opt-in versus a parent opt-in. This AppKit contract does not establish the internal color transform of Liquid Glass.

## G27-18 — Visual reference and measurement

- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.sidebar-background-extension`: Sidebars can float in the Liquid Glass layer while visually rich content extends underneath. NSBackgroundExtensionView can extend content beyond safe areas under titlebar/sidebar/inspector and modifies edge content to fill the container.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
