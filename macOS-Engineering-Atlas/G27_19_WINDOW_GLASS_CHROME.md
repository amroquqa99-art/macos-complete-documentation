# G27-19 — Window chrome, toolbars, sidebars and Liquid Glass

**Target inherited:** macOS 27.2.1 / 26B131. No native Mac capture was available. This round adds version-specific behavior and API contracts; it does not invent corner radii, toolbar heights, sidebar widths, blur values or animation durations.

## The most consequential macOS 27 changes

The Apple Platforms State of the Union (WWDC26 session 102) documents the following at **22:43–24:18**:

- Liquid Glass diffuses complex backgrounds more effectively, with a darkened edge and brighter specular highlights; the user setting spans ultra-clear to fully tinted and responds to accessibility settings.
- macOS 27 supports the Show Borders environment value.
- Sidebars expand to the edges of the window and refract app content and wallpaper.
- Sidebar icons regain the app accent color, helping identify the key window; List and Label APIs support per-item tint.
- Every macOS window receives the same tighter corner radius. Apple does not publish a numeric radius in this session.
- A uniform toolbar edge effect appears automatically when content scrolls beneath floating bars; existing scroll-edge APIs can customize it.

[WWDC26 session 102](https://developer.apple.com/videos/play/wwdc2026/102/) · [Apple Sidebars HIG](https://developer.apple.com/design/human-interface-guidelines/sidebars) · [Apple Toolbars HIG](https://developer.apple.com/design/human-interface-guidelines/toolbars) · [Apple Scroll Views HIG](https://developer.apple.com/design/human-interface-guidelines/scroll-views)

## Window anatomy and AppKit contract

A macOS window is not just a rounded rectangle plus three colored circles. The API exposes distinct frame/content geometry, title visibility, titlebar accessories, toolbar placement, separator policy, standard window buttons, full-screen state and screen coordinate conversion.

| API or behavior | Documented contract | What must be measured |
|---|---|---|
| `NSWindow.frame` | Screen coordinates; includes titlebar | Frame vs content rect, top-left and bottom-left origins, point/pixel conversion |
| `standardWindowButton` | Style-mask-specific close/minimize/zoom/full-screen buttons; can return nil | Actual positions, hitboxes, inactive/hover/pressed states |
| `toolbarStyle` | Default automatic; unified, expanded, preference, unifiedCompact | Height, margins, title placement, overflow threshold |
| `titlebarSeparatorStyle` | Default automatic; explicit value overrides split-view preference | Divider presence, contrast and interaction with sidebar |
| `windowTitlebarLayoutDirection` | Includes title and standard buttons; can follow system RTL language even if app is not localized | Arabic and mixed-locale button/title order |
| `allowsFullHeightLayout` | Defaults true for sidebar/inspector split items | Whether content and sidebar extend through titlebar region |
| `NSBackgroundExtensionView` | Extends content beneath titlebar/sidebar/inspector and modifies edge content to fill bounds | Edge sample, blur, safe-area clipping and source image |

**Do not assign a numeric corner radius yet.** WWDC establishes that macOS 27 uses a consistent tighter radius across windows, but not its value. Measure standard, dialog, sheet, popover and utility surfaces separately before deciding whether the same radius applies to each.

## Toolbar contract

The Apple HIG and AppKit APIs provide a much more specific model than “a translucent horizontal strip”:

1. The toolbar is part of the top window frame, either below or integrated with the titlebar.
2. Toolbar items have no bezel by default. Avoid custom toolbar backgrounds and tinted controls that fight the system material.
3. Place items in leading, center and trailing groups. The HIG recommends no more than three logical groups.
4. The system creates overflow when the window narrows. Do not add a manual overflow menu. Center items may collapse; critical leading/trailing items remain available.
5. Toolbar customization must preserve item identity and group movement. `NSToolbarItemGroup` subitems are attached and dragged as one unit.
6. Mirror every toolbar command in the menu bar because users can hide or customize the toolbar.
7. Keep titles concise; the HIG suggests under 15 characters. Do not use the app name as the window title.
8. The HIG recommends the automatic scroll-edge effect when content scrolls behind a floating toolbar. Hard and soft styles exist, but the effect is not decorative and should not be applied without a scroll view behind it.

### Toolbar styles

| Style | Documented placement |
|---|---|
| automatic | System chooses |
| unified | Toolbar next to the title |
| expanded | Toolbar below the title |
| preference | Toolbar below title with centered items |
| unifiedCompact | Toolbar next to title with reduced margins |

The enum names define placement, not exact geometry. Capture each style on the same app/window and point build before deriving dimensions.

[NSWindow.ToolbarStyle](https://developer.apple.com/documentation/appkit/nswindow/toolbarstyle-swift.enum/unified) · [NSToolbar](https://developer.apple.com/documentation/appkit/nstoolbar/) · [NSToolbarItemGroup](https://developer.apple.com/documentation/appkit/nstoolbaritemgroup) · [NSScrollEdgeEffectStyle](https://developer.apple.com/documentation/appkit/nsscrolledgeeffectstyle)

## Sidebar contract

The macOS sidebar is a navigational surface, not a static column:

- It supports small, medium and large sizes; row height, text size and glyph size change together. Users can alter the sidebar icon size in General settings.
- It can automatically collapse as the window becomes narrow, and should reliably reappear when space returns.
- Show Sidebar and Hide Sidebar belong in familiar View-menu commands or a standard control.
- Keep no more than two hierarchy levels where possible. Use disclosure controls for deeper content.
- Avoid critical information or actions at the bottom edge.
- Sidebar icons normally use the app/system accent color; macOS 27 uses accent tint to clarify the key window. Per-item tint is supported.
- Sidebars can float in the Liquid Glass layer while content extends underneath. The background-extension effect mirrors adjacent content and applies edge modification/blur; it is not a fake duplicate panel.

The `allowsFullHeightLayout` property applies only to sidebar and inspector split-view items and defaults to true. Explicit `titlebarSeparatorStyle` overrides the split-view item's preference.

[Apple Sidebars HIG](https://developer.apple.com/design/human-interface-guidelines/sidebars) · [NSSplitViewItem](https://developer.apple.com/documentation/appkit/nssplitviewitem/allowsfullheightlayout) · [NSBackgroundExtensionView](https://developer.apple.com/documentation/appkit/nsbackgroundextensionview)

## Arabic and RTL is a first-class fixture

AppKit's `windowTitlebarLayoutDirection` includes the standard buttons and title, and generally follows the primary system language. It may return RTL even when the app itself has no RTL localization. The Linux target must not simply mirror the entire window: test titlebar direction, leading/trailing toolbar groups, sidebar placement, window controls, search fields, menu order, mixed Arabic/English titles and path strings independently.

## Exact editorial image references

These are direct image links already present in the visual registry. They are useful for qualitative comparison, not point-calibrated dimensions:

- [glass](https://cdn.macstories.net/images/uploads/2026/09/12/liquid-glass-slider-comparison-1789219103054-3a50da3f6a.png) — `visual.liquid-glass, visual.opacity, visual.transparency, visual.blur, window.toolbar, app.system-settings`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [photos-toolbar](https://cdn.macstories.net/images/uploads/2026/09/12/photos-toolbar-tahoe-golden-gate-1789224483885-d740064450.png) — `app.photos, window.toolbar, visual.visual-hierarchy, window.traffic-lights`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [finder-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/two-windows-gg-tahoe-6c.jpg?quality=90&ssl=1&w=1380) — `app.finder, window.toolbar, window.title-bar, visual.corner-radii, visual.iconography`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [photos-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/photos-compare-tahoe-gg-6c.jpg?quality=90&ssl=1&w=1380) — `app.photos, window.toolbar, visual.depth`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [finder-sidebar-27](https://cdn.macstories.net/images/uploads/2026/09/12/finder-sidebars-tahoe-golden-gate-1789225084243-d4ced91963.png) — `app.finder, window.toolbar, visual.selection-styles, visual.depth`; 27 release-era, exact point build unknown; uncalibrated.

The Apple HIG pages above also embed official toolbar anatomy, standard/compact overflow, sidebar extension and scroll-edge examples. The source Markdown lists the exact embedded image names, but direct binary URLs did not resolve in this session; they remain page-embedded references, not standalone verified image links.

## Proposed capture order

1. Standard Finder window, active and inactive.
2. Unified and expanded toolbar styles, then compact width/overflow transitions.
3. Sidebar small/medium/large, active/inactive accent tint and auto-collapse.
4. Scroll edge automatic/hard/soft against controlled backgrounds.
5. Standard, dialog, sheet, popover and utility corner geometry.
6. Arabic system locale and English-only app titlebar.
7. Show Borders on/off and Reduce Transparency/Increase Contrast.
8. Full-screen entry/exit, titlebar accessories and multi-display movement.

[Machine-readable window chrome contracts](23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) contains 44 fixtures. All captures, geometry, measurements and acceptance values remain null/OPEN.

## Implementation constraints

- Prefer native GTK/Qt windowing and accessibility/event APIs on the Linux target; do not draw fake titlebar controls that intercept window-manager actions incorrectly.
- Keep frame bounds, content bounds, titlebar, toolbar, sidebar and content layer as separate measured regions.
- Model toolbar style and item layout as state, not a fixed bitmap.
- Model sidebar collapse, user-selected size and accent tint as separate state variables.
- Treat Show Borders and accessibility fallbacks as system-level settings, not local decoration toggles.
- Avoid hard-coded radii, alpha, blur or toolbar heights until a reference capture is calibrated.
- Do not copy Apple UI Kit assets or fonts into the Linux build without a clear license basis.

## Current evidence status

- 16 official sources and 15 claims added.
- 28 component records linked to those claims.
- 44 proposed fixtures; zero reference or target captures.
- No numeric corner radius, toolbar height, sidebar width, blur radius or scroll-edge timing claimed.
- No Mac hardware, host changes, independent reviewer or D_AI runtime. D_AI core/research instructions were read; native mission/evidence tools are not connected in this session.
