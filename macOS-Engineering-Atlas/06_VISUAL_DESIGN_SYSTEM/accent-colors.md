# `visual.accent-colors` — Accent Colors

**السلوك الموثّق / Documented scope.** `NSColor.controlAccentColor` يقرأ تفضيل المستخدم؛ وثائق Apple تمنع افتراض مساحة لون بعينها. / Read the current user preference via `controlAccentColor`; do not assume a color space.

**التحقق على البناء المرجعي / Reference fixture.** بدّل اللون في Appearance، ثم قارن قيمة API وعناصر التحكم دون افتراض تغير لون تحديد النص معه. / Change the accent and compare controls without assuming selection color changes in lockstep.

**الأدلة / Evidence:** `visual.accent-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.color`: Apple advises using semantic dynamic colors rather than hard-coded sampled values; colors adapt to appearance, contrast and environmental context, and can vary across releases and color profiles.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
