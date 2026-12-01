# G27-20 — Menu bar, app menus and menu bar extras

**Reference baseline:** macOS 27.2.1 / 26B131 inherited from the atlas; no native capture was available in this round.

## Correct the icon assumption

Do not assume macOS hides every menu-item icon by default. AppKit documents `NSMenuItem.preferredImageVisibility` with three states: `automatic`, `hidden`, and `visible`. New menu items default to **automatic**, where AppKit decides based on system configuration; even `visible` can be overridden in some cases. The HIG recommends familiar, consistent icons for actions, not arbitrary decoration.

- [NSMenuItem.ImageVisibility](https://developer.apple.com/documentation/appkit/nsmenuitem/imagevisibility)
- [NSMenuItem.preferredImageVisibility](https://developer.apple.com/documentation/appkit/nsmenuitem/preferredimagevisibility)
- [Menus HIG](https://developer.apple.com/design/human-interface-guidelines/menus) — updated June 8, 2026

## Menu bar order and hierarchy

The HIG defines the top-level order:

1. Apple menu
2. Active application name
3. File
4. Edit
5. Format
6. View
7. App-specific menus
8. Window
9. Help

The Apple menu is always first at the leading edge. Menu bar extras occupy the trailing edge. The active application name is bold. Prefer short, one-word menu titles; under constrained space the system prioritizes menus and essential extras, reduces spacing, truncates titles and can hide extras.

[The Menu Bar HIG](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) includes the exact menu-bar anatomy illustration and app-menu examples.

## Standard app menus

| Menu | Responsibility | Important parity rules |
|---|---|---|
| App | About, Settings, Services, Hide, Hide Others, Show All, Quit | About first, separator after it, app name bold |
| File | Create/open/recent documents, close windows/tabs | Use Close Tab in tabbed windows; preserve standard commands |
| Edit | Text editing, clipboard, writing direction | Standard controls should expose standard Edit commands |
| Format | Text and document formatting | Include only when the app supports formatted text |
| View | Appearance and visibility of sidebars/toolbars/tabs | Do not put window navigation here |
| App-specific | Domain commands and hierarchy | Include commands even if they also appear elsewhere |
| Window | Navigate/manage windows, tabs, Minimize, Zoom, Full Screen | Provide even for a single-window app; Minimize/Zoom support Full Keyboard Access |
| Help | Search/help resources | Keep help discoverable |

Menu items should remain in a stable set. If a command is unavailable, disable it rather than removing it. Standard keyboard equivalents should be preserved. Dynamic modifier-key alternates are hidden by default, are best kept in menu-bar menus, and must never be the only way to perform an action.

## Menu item model

An item is not just a label and callback. Model title, target/action, enabled/hidden, checked/mixed, highlighted, badge, section-header, submenu, alternate, key equivalent, indentation and accessibility identity separately. Support automatic key-equivalent localization and mirroring for RTL input. The item image does not itself encode checked state; use the state-image properties for on/off/mixed states.

## Menu lifecycle

The menu delegate receives `menuNeedsUpdate` before the menu appears; validation occurs after that callback. Open, close, highlight, key-equivalent and tracking are separate events. For expensive menus use incremental update callbacks rather than blocking the open transition. Before executing an item, revalidate its target and generation; a menu that stayed open while its target disappeared must not execute stale work.

This extends [G27-17 control microstates](G27_17_CONTROL_MICROSTATES.md), rather than replacing its menu state model.

## Menu bar extras

AppKit `NSStatusItem` supports fixed width, square width (equal to status-bar thickness) and variable width (tracks content). The status bar may temporarily hide an item when space is insufficient while `isVisible` still returns true. Users can manually remove extras; `autosaveName` restores their visibility state. The app must retain the object returned by `statusItem(withLength:)`, or it is removed when deallocated.

SwiftUI `MenuBarExtra` is a persistent menu-bar scene with automatic, menu and window styles. The window style is a popover-like interface with standard controls. A utility app whose only interface is a menu-bar extra terminates if the user removes that extra; `LSUIElement=true` suppresses its Dock and application-switcher icon.

- [NSStatusItem](https://developer.apple.com/documentation/appkit/nsstatusitem)
- [NSStatusBar.statusItem(withLength:)](https://developer.apple.com/documentation/appkit/nsstatusbar/statusitem%28withlength%3A%29)
- [MenuBarExtra](https://developer.apple.com/documentation/swiftui/menubarextra)
- [MenuBarExtraStyle](https://developer.apple.com/documentation/swiftui/menubarextrastyle)

## Full-screen visibility is not the global Dock preference

`NSApplication.PresentationOptions` controls application presentation, typically full-screen or kiosk apps. It is not a public API for changing the user's global Dock/menu-bar preference. The combinations are constrained: hide and auto-hide variants are mutually exclusive; hiding the menu bar requires hiding the Dock; auto-hiding the menu bar requires hiding or auto-hiding the Dock; autoHideToolbar requires fullScreen and autoHideMenuBar. Invalid combinations raise an exception.

[NSApplication.PresentationOptions](https://developer.apple.com/documentation/appkit/nsapplication/presentationoptions-swift.struct)

## Exact visual reference

- [macOS 27 app menu and menu-bar screenshot](https://cdn.macstories.net/images/uploads/2026/09/12/download-1789223230153-5996c7aeb0.png) — direct editorial image link from the existing visual registry; useful for qualitative layout only, not calibrated geometry.
- [Apple Menu Bar HIG](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) — official page with embedded menu-bar anatomy and app-menu imagery.
- [Apple Menus HIG](https://developer.apple.com/design/human-interface-guidelines/menus) — official page with menu grouping and icon guidance.

## Test plan

The [machine-readable contract](23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) defines 45 fixtures: menu order, app menu, disabled vs hidden commands, icon visibility modes, dynamic alternates, validation timing, standard shortcuts, Arabic RTL shortcuts, menu-bar extras width/overflow/removal, MenuBarExtra menu/window styles, and full-screen visibility constraints.

All reference/target captures, geometry, interaction traces and measurements are null; acceptance remains OPEN. No menu width, row height, tracking delay or animation timing is guessed.

## Evidence status

- 15 official source records and 13 claims added.
- 15 component records linked.
- 45 fixtures proposed; zero executed.
- The direct menu screenshot is editorial, not a calibrated native capture.
- No Mac hardware, host changes, independent reviewer or D_AI runtime. D_AI core/research instructions were read; native mission/evidence tools are not connected.
