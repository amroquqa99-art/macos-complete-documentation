# `visual.blur` — Blur

**السلوك الموثّق / Documented scope.** الزجاج `regular` يطمس الخلفية ويعدّل سطوعها؛ لا يحدد المصدر نوع مرشّح أو نصف قطر. / Regular glass blurs and adapts backdrop luminance; no filter coefficients are specified.

**التحقق على البناء المرجعي / Reference fixture.** استخدم أنماط خطوط متدرجة التردد؛ سجّل نتيجة كل مقياس شاشة دون تسمية المرشح الداخلي. / Use line patterns at multiple frequencies and label results by display scale.

**الأدلة / Evidence:** `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Backdrop sampling ownership

`visual.l07b-backdrop-domain` distinguishes AppKit's standard-material within-window and behind-window modes. The former samples content inside the same window; the latter depends on desktop or other-window content. Do not assume SwiftUI glass uses identical internal rendering. Test both domains with distinct synthetic patterns, then capture toolbars and popovers separately.

## G27-04 — Rendering and motion contracts (partial)

- `g27-04.gtk-snapshot`: GTK snapshot blur operates on image content recorded until pop; this API alone does not establish cross-window backdrop access.
- `g27-04.qt-shader-fallback`: Qt Quick ShaderEffect supports custom vertex and fragment shaders but may be unavailable on software rendering backends.

Independent candidate: Only sample authorized scene content; ordinary apps use their own texture domain. Probe compositor support separately and fall back to opaque semantic material if shader fails. Do not infer Apple's kernel.

[Calibration and rendering handoff](../G27_04_VISUAL_MOTION_RENDERING_CONTRACTS.md). Reference measurements remain UNKNOWN.

## G27-18 — Visual reference and measurement

- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.
- `g27-19.sidebar-background-extension`: Sidebars can float in the Liquid Glass layer while visually rich content extends underneath. NSBackgroundExtensionView can extend content beyond safe areas under titlebar/sidebar/inspector and modifies edge content to fill the container.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
