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
