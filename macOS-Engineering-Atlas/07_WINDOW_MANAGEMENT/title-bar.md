# `window.title-bar` — Title bar

**Scope / النطاق:** AppKit visibility and configurable desktop actions / إظهار العنوان وإجراءات سطح المكتب القابلة للتخصيص.

| Aspect | العربية / English |
|---|---|
| Appearance | `titleVisibility` افتراضيًا `visible` في AppKit؛ Sheet لا تعرض عنوانًا مهما كان الإعداد. / AppKit defaults to `visible`; a sheet never displays its title. |
| Input | إجراء النقر المزدوج قابل للاختيار: Fill أو Zoom أو Minimize أو No Action. سحب شريط العنوان مدخل نقل للنوافذ القابلة للنقل. / Double-click is configurable; dragging the bar can move eligible windows. |
| Edge | إخفاء النص لا يثبت غياب عناصر التحكم أو زوال ملكية التركيز. مناطق السحب عند دمج Toolbar غير مقاسة. / Do not infer control presence or key eligibility from title text alone. |
| Translation | نمذج حالة العنوان وإجراء النقر وحدود السحب كخصائص مستقلة. / Separate text visibility, action mapping and drag hit region. |
| Verification | `WIN-15`: بدّل الإجراءات الأربعة على نفس نافذة الاختبار وقارن إطارها وحالتها؛ اعرض Sheet بعنوان مضبوط. / Compare all four actions and verify a configured sheet title remains hidden. |

**Evidence / الدليل:** `windows.title-visibility`, `windows.title-bar-actions`, `apple.windows.guide`.

## G27-02 — Current shell behavior (partial)

- `g27-02.double-click`: A reported 27.0.1 configuration offers Fill, Zoom, Minimize and No Action as distinct title-bar double-click choices.
- `g27-02.minimize-destination`: The same walkthrough reports a separate preference controlling whether minimized windows go to their application icon or a separate Dock area.

Candidate Linux contract: Dispatch one configured action only; Fill, Zoom and fullscreen are independent, minimize destination is separate. Defer actual frame calculation to the compositor and preserve previous geometry.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.naturo-limit`: Naturo currently documents Windows 10/11 as its supported primary platform; macOS is coming soon and Linux is a placeholder. Do not select it for this atlas's current native desktop capture workflow.
- `g27-18.web-scanner-limit`: Visual Regression Scanner captures Playwright-rendered web pages from sitemaps and performs pixel diffs; it is not a native macOS or GNOME desktop screenshot harness.
- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.
- `g27-19.show-borders`: macOS 27 supports the Show Borders environment value so custom controls can adapt to the user's border preference. Exact API and resulting pixel treatment require implementation-level verification.
- `g27-19.toolbar-layout-groups`: Toolbar controls occupy leading, center and trailing groups. Keep groups logical and limited; leading navigation and trailing critical actions remain available, center items may customize and collapse; aim for at most three groups.
- `g27-19.toolbar-overflow`: macOS automatically moves toolbar items that no longer fit into system overflow. Do not add a manual overflow menu; preserve essential leading/trailing items and test resize thresholds and customization.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).
- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.
- `g27-19.toolbar-style-enum`: ToolbarStyle defaults to automatic and includes unified, expanded, preference and unifiedCompact. These are distinct placement/spacing modes; no exact heights or margins are inferred from enum semantics.
- `g27-19.splitview-separator`: titlebarSeparatorStyle defaults to automatic and overrides NSSplitViewItem preferences when explicitly set. allowsFullHeightLayout defaults true and applies only to sidebar/inspector split-view items.
- `g27-19.rtl-titlebar`: AppKit titlebar direction includes standard window buttons and title; it generally follows the primary system language and can be RTL even when the app lacks RTL localization. Arabic capture fixtures must test actual button/title placement.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-resize`: macOS 27 supports resizing the iPhone Mirroring window for compatible iOS 27 devices/apps. Some apps adapt their layouts; others scale. App sizes can be remembered per app. View presets can restore iPhone size or choose actual/zoomed sizes.

[Full feature matrix, exact image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-window-presets`: The View menu offers iPhone Size, Actual Size, Zoom In and Zoom Out; keyboard shortcuts include Command-plus, Command-minus and Command-0 for size presets, with Command-9 returning to iPhone Size. Apps can reopen at their last resized size.
- `g27-22.iphone-mirroring-app-adaptivity`: iOS 27 apps running in resizable iPhone Mirroring environments must adapt to changing scene bounds. Do not hard-code portrait orientation, device idiom or UIScreen.main as the scene's active display; use scene/window geometry, size classes and current traits.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).

## G27-23 secondary review evidence

- `g27-23.review-app-ui-observations`: independent macOS 27 reviews report app/sidebar and window-chrome refinements. These are state-discovery leads only; do not infer exact titlebar geometry, radii or material values from review images. See [G27-23 visual references](../G27_23_NATIVE_APP_WORKFLOWS.md).
