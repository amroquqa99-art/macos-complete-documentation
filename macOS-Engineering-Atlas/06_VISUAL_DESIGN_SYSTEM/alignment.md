# `visual.alignment` — Alignment

**السلوك الموثّق / Documented scope.** توصي Apple بمحاذاة العناصر المرتبطة ودعم leading/trailing في اتجاه القراءة. / Align related content and use reading-direction-aware placement.

**التحقق على البناء المرجعي / Reference fixture.** قارِن شاشة عربية وإنجليزية، ولا تعكس تلقائيًا رسومات لا تتعلق بالاتجاه. / Compare Arabic/English layouts without mirroring unrelated artwork automatically.

**الأدلة / Evidence:** `visual.layout-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.rtl-titlebar`: AppKit titlebar direction includes standard window buttons and title; it generally follows the primary system language and can be RTL even when the app lacks RTL localization. Arabic capture fixtures must test actual button/title placement.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.rtl-key-equivalents`: NSMenuItem supports automatic key-equivalent localization and mirroring when interface direction changes. Test Arabic keyboard layouts and logical shortcut meaning instead of mirroring glyphs blindly.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
