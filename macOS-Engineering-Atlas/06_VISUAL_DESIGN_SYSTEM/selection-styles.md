# `visual.selection-styles` — Selection Styles

**السلوك الموثّق / Documented scope.** Appearance يوفّر تفضيل لون تمييز النص منفصلًا عن لون عناصر التحكم. لا تعمّم على صفوف القوائم أو تركيز لوحة المفاتيح. / Text highlight is a distinct preference from control color; list selection and keyboard focus are separate.

**التحقق على البناء المرجعي / Reference fixture.** قارن تحديد النص وصف قائمة مركز وغير مركز، وسجّل القيم دون استنتاج اشتراكها في دور واحد. / Compare text and list selection before and after focus loss.

**الأدلة / Evidence:** `visual.appearance-modes`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-17 — Control microstates (partial)

- `g27-17.menu-state`: Menu-bar commands, context actions and pop-up choices have different scopes; checkmarks may convey current formatting choices. Independent Linux candidate: Keep checked, highlighted, enabled and focus independent; preserve actual command identity across locale changes.
- `g27-17.outline`: Outline views expose expansion state and may notify selection changes during mouse tracking. Independent Linux candidate: Keep stable item IDs, expansion, focus and selection distinct; cancel stale selection after removal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.show-borders`: macOS 27 supports the Show Borders environment value so custom controls can adapt to the user's border preference. Exact API and resulting pixel treatment require implementation-level verification.
- `g27-19.toolbar-appearance`: In macOS, the toolbar is in the top window frame, below or integrated with the titlebar; items have no bezel. Mirror every toolbar command in the menu bar, avoid custom toolbar backgrounds/tinted controls, and keep titles concise (under 15 characters per HIG).

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-icon-visibility`: NSMenuItem image visibility defaults to automatic, where AppKit considers system configuration; explicit hidden and visible modes exist. Do not hard-code all menu icons hidden or visible. Use familiar icons consistently within logical groups.
- `g27-20.menu-item-state`: Menu items have independent enabled, hidden, checked/mixed, highlighted, badge, section-header, submenu, alternate and key-equivalent state. Automatic key-equivalent localization and mirroring are available.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
