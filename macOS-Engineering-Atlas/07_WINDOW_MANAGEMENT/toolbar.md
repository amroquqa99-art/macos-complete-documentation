# `window.toolbar` — Window toolbar

**Scope / النطاق:** `NSToolbar` / شريط أدوات AppKit.

| Aspect | العربية / English |
|---|---|
| Placement | أعلى المحتوى وأسفل شريط العنوان أو مدمج به. / Above the content, below or integrated with the title bar. |
| State | `NSToolbarItem` يمثل عنصرًا؛ يمكن تخصيص الأدوات، ويمكن لمعرّف مشترك مزامنة العناصر والحالة بين أشرطة متعددة. / Items can be customized; a shared identifier supports synchronization. |
| Edge | قارن مساحة ضيقة وقوائم فائض وإجراءات مخفية في اختبار منفصل؛ ترتيب الاختزال غير مثبت هنا. / Test narrow widths and overflow; no collapse priority is established here. |
| Translation | احفظ المعرّفات وترتيب الإجراءات مستقلين عن طريقة العرض؛ جرّب GTK أو Qt ضمن التطبيق المالك. / Persist IDs and action order independently of presentation. |
| Verification | `WIN-16`: قارن شريطين بمعرّف مشترك وآخر مستقل، وافحص التنقل بلوحة المفاتيح بعد التخصيص. / Compare shared and independent toolbars, then check keyboard navigation. |

**Evidence / الدليل:** `windows.toolbar-items`; material, dimensions and accessibility behavior are unmeasured / المادة والأبعاد والإتاحة غير مقاسة.

## G27-01 — Golden Gate experience contracts

- `g27.hard-edge`: Automatic scroll-edge style uses a hard edge for free-floating title text.
- `g27.scroll-edge`: Standard floating toolbars gain a continuous top treatment as content scrolls below them, with customizable scroll-edge effects.
- `g27.sidebar`: In adopting AppKit interfaces, edge-reaching sidebars retain background content effects; selected text is semibold and bordered toolbar controls over a sidebar use glass.

Independent implementation boundary: Maintain action IDs, keyboard focus and overflow independently of scroll presentation. Candidate states: no underlap, underlap, hard edge when free-floating title text requires it. No measured transition threshold.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.

## G27-06 — Shared interaction semantics (partial)

- `g27-06.search-history`: Apple's design guidance supports recent-search menus, removable history, distinguishable suggestions, scope controls, token filters and explicit empty-result presentation.
- `g27-06.search-overflow`: Toolbar search can shrink to an icon at narrow widths; activation expands the field and moves excess toolbar items to an overflow menu.
- `g27-06.search-placement`: WWDC26 recommends toolbar search for multi-column or detail-content search, and sidebar placement when the sidebar content is the search scope.

Independent Linux candidate: Search scope, text, tokens, query generation, focus, expansion and action overflow are independent. Do not lose typed text, cursor position or command IDs when width changes. Cancel stale results and show scope, pending, empty and failure separately.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.disclosure`: Disclosure controls reveal related functionality; the save sheet is an example. Independent Linux candidate: Collapse preserves input and focus when possible; no unrequested action on reveal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.
- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.show-borders`: macOS 27 supports the Show Borders environment value so custom controls can adapt to the user's border preference. Exact API and resulting pixel treatment require implementation-level verification.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.
- `g27-19.toolbar-layout-groups`: Toolbar controls occupy leading, center and trailing groups. Keep groups logical and limited; leading navigation and trailing critical actions remain available, center items may customize and collapse; aim for at most three groups.
- `g27-19.toolbar-overflow`: macOS automatically moves toolbar items that no longer fit into system overflow. Do not add a manual overflow menu; preserve essential leading/trailing items and test resize thresholds and customization.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).
- `g27-19.toolbar-style-enum`: ToolbarStyle defaults to automatic and includes unified, expanded, preference and unifiedCompact. These are distinct placement/spacing modes; no exact heights or margins are inferred from enum semantics.
- `g27-19.splitview-separator`: titlebarSeparatorStyle defaults to automatic and overrides NSSplitViewItem preferences when explicitly set. allowsFullHeightLayout defaults true and applies only to sidebar/inspector split-view items.
- `g27-19.rtl-titlebar`: AppKit titlebar direction includes standard window buttons and title; it generally follows the primary system language and can be RTL even when the app lacks RTL localization. Arabic capture fixtures must test actual button/title placement.
- `g27-19.toolbar-item-groups`: NSToolbarItemGroup subitems are attached and dragged as a single item; the system adapts presentation to available space/settings, and a subitem action takes precedence over the group action.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-23 secondary review evidence

- `g27-23.review-app-ui-observations`: independent macOS 27 reviews report toolbar-legibility and app chrome refinements. These are qualitative observations, not measured toolbar heights, spacing or scroll-edge timing. See [G27-23 visual references](../G27_23_NATIVE_APP_WORKFLOWS.md).
