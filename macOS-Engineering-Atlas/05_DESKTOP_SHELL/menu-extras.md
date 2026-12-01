# `shell.menu-extras` — Status items

**Contract / العقد.** عناصر حالة قد تفتح تفاصيل أو أدوات تحكم. يصف دليل Apple `Command` مع السحب لإعادة ترتيب عناصر الحالة أو إخراجها من الشريط؛ `NSStatusBar` يدير عناصر التطبيقات، ويحذّر من عدم ضمان ظهورها مع المساحة المحدودة. / Status items can expose controls and activity. The guide documents Command-drag; AppKit warns that availability is not guaranteed.

**Boundaries / الحدود.** لا تضمن أن كل عنصر ثابت أو تابع لواجهة `NSStatusBar` العامة. وفّر مدخلًا بديلًا إلى وظيفة التطبيق ولا تجعل غياب العنصر دليلًا على توقف الخدمة. / Do not infer API ownership or service failure from a missing status icon.

**Evidence and acceptance / الدليل والقبول.** `shell.status-items`. `SHELL-02`: اختبر عنصرًا قابلًا للنقل قبل وبعد سحب Command، وعنصر تطبيق تجريبي تحت ضيق المساحة؛ افحص الوصول البديل. / Test reorder and constrained layout with an app-owned fallback. Exact eviction order is unknown.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-bar-order`: macOS menu order is app name, File, Edit, Format, View, app-specific menus, Window and Help; Apple menu is first on the leading side and menu bar extras occupy the trailing side.
- `g27-20.menu-title-space`: Prefer short one-word menu titles. When space is constrained, the system prioritizes app menus and essential extras, then may reduce spacing or truncate titles and hide some extras.
- `g27-20.menu-bar-extras`: NSStatusItem supports fixed, square and content-driven variable width. isVisible can remain true while temporarily hidden for lack of space; manual removal and autosave persist visibility. Retain the returned status item or it is removed.
- `g27-20.menubarextra-scenes`: SwiftUI MenuBarExtra is a persistent menu-bar scene with automatic, menu and popover-like window styles. A menu-only utility app can terminate when its extra is removed; LSUIElement hides it from Dock and app switcher.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.control-center-customization`: Users can add, remove, reorder and resize supported Control Center modules; pin selected controls to the menu bar. Module inventory includes AirDrop, Wi-Fi, Focus, Sound, Now Playing, Battery, Accessibility and Fast User Switching.
- `g27-21.control-widgets`: On Mac, apps can offer controls users place in Control Center or as menu-bar items. Controls are button/toggle actions; ControlCenter APIs expose configured controls and reload/update behavior.
- `g27-21.live-activities-mac-future`: Mac can mirror Live Activities from a nearby iPhone; creating Live Activities for Mac apps requires macOS 27.3 or later. This is outside the inherited macOS 27.2.1 / 26B131 baseline and must be a deferred version-gated feature.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
