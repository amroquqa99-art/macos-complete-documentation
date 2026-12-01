# `window.traffic-lights` — Standard title-bar controls

**Scope / النطاق:** standard close, minimize and green control entry points / مداخل الإغلاق والتصغير والتحكم الأخضر القياسية.

| Aspect | العربية / English |
|---|---|
| Inputs | زر الإغلاق يغلق النافذة عند قبول الطلب؛ الأصفر يصغّرها؛ الأخضر يدخل Full Screen لنافذة مدعومة ويعرض خيارات ترتيب عند التحويم. / Close requests window closure, yellow minimizes, green enters supported Full Screen and can expose layout options on hover. |
| Presence | `standardWindowButton(_:)` قد يعيد `nil`؛ ميّز زرًا مفقودًا عن زر موجود غير قابل للتفعيل. / A requested control can be absent; distinguish missing from disabled. |
| Edge | لا تفترض أن اللوحات وSheets تملك نفس الأزرار. قارن نافذة عادية ومعدّلة، وافحص أسماء الإجراءات عبر الوصول. / Compare different window classes and accessibility actions. |
| Translation | افصل دلالة الزر عن لونه، واشتق التفعيل من إمكانات النافذة. / Decouple semantic action from color and derive enablement from capabilities. |
| Verification | `WIN-15`: اختبر وجود الأزرار والإجراءات بصورة منفصلة، واجمع لقطات idle/hover/pressed عند توفر Mac. / Verify presence separately from dispatch; capture interaction states on hardware. |

**Evidence / الدليل:** `windows.optional-controls`, `windows.commands`, `windows.full-screen-controls`, `windows.tile-entry`. Pixel dimensions and hover timing remain unknown / الأبعاد وتوقيت التحويم غير مقاسين.

## G27-02 — Current shell behavior (partial)

- `g27-02.button-actions`: The red control closes, yellow minimizes, and green enters full screen; green-control hover exposes arrangement options.

Candidate Linux contract: Keep hit regions and appearance distinct. Expose hover menu independently of click, preserve keyboard and accessible actions, and do not collapse close-window into quit-app.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-18 — Visual reference and measurement

- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.
- `g27-19.show-borders`: macOS 27 supports the Show Borders environment value so custom controls can adapt to the user's border preference. Exact API and resulting pixel treatment require implementation-level verification.
- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.
- `g27-19.rtl-titlebar`: AppKit titlebar direction includes standard window buttons and title; it generally follows the primary system language and can be RTL even when the app lacks RTL localization. Arabic capture fixtures must test actual button/title placement.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
