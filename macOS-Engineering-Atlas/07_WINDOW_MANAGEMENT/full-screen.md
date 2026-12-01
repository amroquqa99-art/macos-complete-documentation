# `window.full-screen` — Full Screen

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | وضع ملء الشاشة لنافذة مدعومة، يمكن الوصول إليه من زر النافذة الأخضر. مقارنة الإصدارات مؤجلة. / Supported windows can enter Full Screen from the green control. |
| 6–9: visuals | نافذة تملأ الشاشة، مع ظهور شرطي لشريط القوائم وDock. أبعاد المناطق وطبقاتها الدقيقة غير مقاسة. / Full-screen window with conditional menu bar and Dock; edge geometry unmeasured. |
| 10–14: states, transitions, I/O | نافذة سطح مكتب → Full Screen → خروج. يُظهر الاقتراب من الحافة الملائمة شريط القوائم أو Dock حسب السياق والإعداد. تظهر المصغرة في Spaces bar. / Enter or exit via green controls; edge interaction can expose bars; Spaces bar shows the full-screen item. |
| 15–16: motion, sound | مدد إنشاء Space والانتقال والإغلاق والإلغاء والصوت غير مثبتة. / Space transition timing, interruption and sound unverified. |
| 17–19: dependencies, relations, APIs | `shell.spaces`, `shell.dock`, `window.split-view`, `shell.menu-bar`. لا افتراض لداخل WindowServer. / Workspaces and bars participate; WindowServer internals are not inferred. |
| 20–23: edges, preferences, AX, variants | قارن إخفاء شريط القوائم بـ `Never`، وجرّب الاتجاهات الثلاثة لـ Dock، وReduce Motion، وشاشة تُفصل بعد الدخول. / Compare menu policy to Never, all Dock alignments, Reduce Motion and display removal. |
| 24–25: implementation | افصل التزام عميل التطبيق بحالة fullscreen عن عضوية workspace. / Separate client fullscreen configuration from workspace membership. |
| 26–29: evidence, tests, acceptance, sources | `windows.full-screen-controls`, `apple.windows.full-screen`, `apple.spaces.guide`. قارن إجراء Fill وإدخال Full Screen لنفس النافذة؛ افحص Spaces bar وظهور الشريط عند الحافة. / Test Fill vs Full Screen on one window; inspect Spaces bar and edge-triggered controls. |
| 30–32: confidence, unknowns, limits | سلوك الواجهة العام موثق؛ استعادة الإطار وشروط الشاشات المتعددة لم ترصد مباشرة. / Family guide evidence; restore geometry and multi-display arbitration unobserved. |

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.fullscreen-presentation`: NSApplication.PresentationOptions are app presentation controls for full-screen/kiosk contexts, not a general user Dock setting. hideDock/autoHideDock and hideMenuBar/autoHideMenuBar are mutually exclusive; hideMenuBar requires hideDock, and autoHideMenuBar requires hideDock or autoHideDock.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
