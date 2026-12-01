# `window.multiple-displays` — Windows on multiple displays

**Scope / النطاق:** display topology and window work areas / طوبولوجيا العرض ومساحات العمل.

| Aspect | العربية / English |
|---|---|
| Topology | دعم الشاشات الخارجية مرتبط بطراز Mac. يرسل AppKit `didChangeScreenParametersNotification` عند تغيير التهيئة؛ الإشعار لا يحتوي `userInfo`. / Support is model-specific; AppKit posts a configuration notification without a change payload. |
| Work area | أعد قراءة `NSScreen.visibleFrame`: يعتمد على الإعدادات، ويستبعد مناطق Dock وشريط القوائم المعروفة من العقد، وقد يحتفظ بمنطقة حافة مع الإخفاء التلقائي. / Refresh `visibleFrame`; it is settings-dependent and may reserve an auto-hide boundary. |
| Variants | `Displays have separate Spaces` يؤثر على إتاحة Dock وعلى Split View في الشاشات الأخرى. / Separate Spaces conditions Dock availability and secondary-display Split View. |
| Edge | فصل الشاشة وإعادتها: سجّل أين تُنقل النوافذ وأين تستقر، ولا تفترض شاشة استرداد أو سياسة لاستعادة موضع بعينه. / Capture relocation and do not assume fallback output or position restoration. |
| Translation | احسب خريطة الإخراج من قائمة حديثة، وميّز logical coordinates عن backing pixels. / Read fresh output state and keep logical coordinates separate from pixels. |
| Verification | `WIN-20`: قارن وضع الامتداد قبل الفصل وبعده، مع تسجيل `frame` و`visibleFrame` لكل شاشة. / Compare extended topology and window bounds before and after output removal. |

**Evidence / الدليل:** `windows.display-work-area`, `dock.display-availability`, `windows.split-setup`. Relocation and animation are unmeasured / إعادة الموضع والحركة غير مقاستين.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.backing-scale`: AppKit exposes conversion between window points and backing pixels. backingScaleFactor is 2.0 for high-resolution scaled modes and 1.0 otherwise, but is not physical pixel density and should not drive layout calculations.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
