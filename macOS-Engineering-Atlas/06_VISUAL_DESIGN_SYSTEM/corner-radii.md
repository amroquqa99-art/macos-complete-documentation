# `visual.corner-radii` — Corner Radii

**السلوك الموثّق / Documented scope.** شكل Capsule موثّق كافتراضي لـ glassEffect؛ لا يعني أنه نصف قطر ثابت أو قياس لحواف Dock أو أي نافذة. / The SwiftUI default shape is Capsule; this does not specify a fixed radius or extend to shell components.

**التحقق على البناء المرجعي / Reference fixture.** قارن عرضين بارتفاعين مختلفين مع شكل افتراضي ومخصص، ثم اجمع قياسات Dock مستقلة. / Compare default and custom shapes at two heights; capture Dock geometry independently.

**الأدلة / Evidence:** `visual.glass-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-01 — Golden Gate experience contracts

- `g27.window-radius`: Apple describes a smaller, more consistent window-corner radius in macOS 27 relative to the previous design. No point value is stated.
- `g27.concentric`: AppKit 27 provides container-relative corner configuration for participating views, with a minimum radius option.

Independent implementation boundary: Separate outer window, nested control and icon-mask geometry. Candidate concentric geometry follows parent curvature with a lower bound; the exact Apple function and radius in points are unknown. Compare same window geometry at 1x/2x and fractional Linux scale.

[Experience work plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.

## G27-18 — Visual reference and measurement

- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
