# `shell.menu-bar` — Menu bar

**Contract / العقد.** شريط أعلى الشاشة يجمع قائمة Apple وقوائم التطبيق النشط وعناصر الحالة ومدخلَي Control Center وNotification Center. التاريخ والوقت يفتحان Notification Center. إعداد الإخفاء التلقائي يتيح إظهاره عند الحافة العليا. / The top bar combines system commands, active-app commands, status items and system entry points. Date/time opens Notification Center; auto-hide can reveal the bar at the top edge.

**Boundaries / الحدود.** افصل تغيّر التطبيق النشط عن ظهور الشريط وإعادة ترتيب عناصر الحالة. لا تفترض أن كل عنصر يَظهر عند نقص المساحة أو أن الدليل يثبت انعكاس ترتيب العناصر في RTL. / Track activation, visibility and item placement independently. Overflow priority, RTL order, geometry and reveal latency are unmeasured.

**Evidence and acceptance / الدليل والقبول.** `shell.menu-bar-regions`, `shell.status-items`. في `SHELL-01` بدّل بين تطبيقين، ثم فعّل الإخفاء واختبر الحافة بصورة مستقلة. / Switch apps, verify visible commands follow activation, then test auto-hide separately.

## G27-02 — Current shell behavior (partial)

- `g27-02.overflow`: When available width is insufficient, the 27 release article describes a compact indicator that exposes hidden menu-bar items on activation.
- `g27-02.battery-layout`: The September review reports an optional percentage inside the battery icon and a revised rounded shape; patch-build geometry is not established.
- `g27-02.overflow-conflict`: The September review reports notch-related hiding rather than an accessible overflow treatment. Preserve as a potential version/configuration conflict with the official overflow article.

Candidate Linux contract: Separate stable item order from visible projection and reserved safe areas. Candidate overflow list preserves hidden item access and keyboard focus. Do not equate a notch with overflow priority; compare 27.0 and 27.2.1 across notched and external displays. Battery text must remain accessible.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.materials`: Apple separates Liquid Glass as a functional controls/navigation layer from standard content-layer materials. Regular and clear variants serve different backdrops; AppKit material and blending mode are context- and settings-dependent.
- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.show-borders`: macOS 27 supports the Show Borders environment value so custom controls can adapt to the user's border preference. Exact API and resulting pixel treatment require implementation-level verification.
- `g27-19.toolbar-layout-groups`: Toolbar controls occupy leading, center and trailing groups. Keep groups logical and limited; leading navigation and trailing critical actions remain available, center items may customize and collapse; aim for at most three groups.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-bar-order`: macOS menu order is app name, File, Edit, Format, View, app-specific menus, Window and Help; Apple menu is first on the leading side and menu bar extras occupy the trailing side.
- `g27-20.menu-title-space`: Prefer short one-word menu titles. When space is constrained, the system prioritizes app menus and essential extras, then may reduce spacing or truncate titles and hide some extras.
- `g27-20.app-menu-structure`: The active app name is bold. The app menu begins with About, followed by a separator, Settings and app-level commands, then Services, Hide, Hide Others, Show All and Quit in the documented order.
- `g27-20.menu-bar-extras`: NSStatusItem supports fixed, square and content-driven variable width. isVisible can remain true while temporarily hidden for lack of space; manual removal and autosave persist visibility. Retain the returned status item or it is removed.
- `g27-20.fullscreen-presentation`: NSApplication.PresentationOptions are app presentation controls for full-screen/kiosk contexts, not a general user Dock setting. hideDock/autoHideDock and hideMenuBar/autoHideMenuBar are mutually exclusive; hideMenuBar requires hideDock, and autoHideMenuBar requires hideDock or autoHideDock.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.control-center-privacy-indicators`: Menu-bar privacy indicators: orange microphone, green camera, purple system-audio recording and location arrow. Only one privacy dot appears at a time; Control Center can identify apps using sensors.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-notifications-distance`: Interactive iPhone Mirroring requires the iPhone nearby and locked. Mirrored iPhone notifications can still appear when the iPhone is not nearby, provided the iPhone is powered on; notification mirroring is a separate service state.
- `g27-22.iphone-mirroring-live-activities`: Live Activities from iPhone appear in the Mac menu bar; selecting one can open the related app in iPhone Mirroring. Live Activities require macOS Tahoe 26 or later, while basic iPhone Mirroring begins at macOS Sequoia 15.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
