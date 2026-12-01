# `input.keyboard-shortcuts` — Keyboard Shortcuts

**السلوك الموثّق / Documented behavior.** تحقق من الأمر الظاهر في قائمة التطبيق؛ الاختصار قد يتغير مع اللغة والتخطيط والإعداد. / Check displayed app-menu commands; shortcut resolution can vary by layout and configuration.

**رصد مرجعي / Reference fixture.** قارن قائمة تطبيق واحد في تخطيطين وافحص وجود تعارض مع اختصار عام. / Compare app-menu shortcuts and global conflicts under two layouts.

**الأدلة / Evidence:** `input.key-routing`, `app.feature.shortcuts-customization`, `app.feature.shortcut-conflicts`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.app-window`: Application switching follows recent app use, whereas the grave-key combination cycles windows within the active app; physical keyboard layout matters.
- `g27-10.gtk-scope`: GTK shortcut scope distinguishes widget-local, nearest shortcut manager and root-widget routing; global in GTK does not imply desktop-global.
- `g27-10.hide-minimize`: Hide-app, hide-other-apps, minimize-window, minimize-app-windows, close-window and quit-app are distinct operations.
- `g27-10.portal-binding`: Portal bindings are session-scoped, may be partially granted, and return effective trigger descriptions. Version 2 adds configuration UI.
- `g27-10.portal-events`: Activation and deactivation carry session and shortcut IDs; activation token is optional and timestamp base is unspecified; shortcut changes have a separate signal.

Independent Linux candidate: Stable semantic action IDs, context, layout and effective binding. Shell routes app switching separately from cycling windows in an app. Portal activation requires actual granted binding, valid session, and optional native activation token; no timestamp comparison across unrelated clocks. GTK global means root-widget scope, not shell-global.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.file-view-window-menus`: File manages documents and Close; View customizes window appearance; Window navigates/manages windows. Provide a Window menu even for a single-window app and include Minimize and Zoom for Full Keyboard Access.
- `g27-20.menu-command-visibility`: Keep the same menu-item set visible; disable unavailable actions instead of hiding them. Preserve standard keyboard equivalents and expose app commands in the menu bar even when also available elsewhere.
- `g27-20.rtl-key-equivalents`: NSMenuItem supports automatic key-equivalent localization and mirroring when interface direction changes. Test Arabic keyboard layouts and logical shortcut meaning instead of mirroring glyphs blindly.
- `g27-20.dynamic-menu-alternates`: Modifier-key alternates are hidden by default and are best used for advanced shortcuts in menu-bar menus. They must never be the only way to perform an action; one modifier is preferred.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.spotlight-browse-modes`: Spotlight exposes Applications, Files, Actions and Clipboard browse modes. Command-1..4 select them; Tab searches within an app; slash filters; Space opens Quick Look; Command reveals path; Return opens.
- `g27-21.spotlight-activity-indexing`: NSUserActivity.isEligibleForSearch defaults false and can donate user-initiated activity to the on-device index. CSSearchQuery searches the app's indexes; neither API is a public way to draw or skin the system Spotlight panel.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
