# `shell.application-menus` — Application menus

**Contract / العقد.** تظهر قائمة التطبيق بجوار Apple Menu ويتقدّمها اسم التطبيق النشط. يستطيع AppKit الوصول إلى القائمة عبر `NSApplication.mainMenu` أو استبدالها؛ File وEdit وWindow أمثلة تتغير حسب التطبيق. / The active app provides commands beside the Apple menu; AppKit reads or replaces its `mainMenu`.

**Boundaries / الحدود.** افصل هوية التطبيق النشط عن نافذة `key` وعن الترتيب المرئي. سجّل تفعيل أو تعطيل كل أمر في سياقه؛ لا تفترض أن File أو Edit متطابقتان بين التطبيقات. / Track activation, key window and stacking separately. Record command availability in context.

**Evidence and acceptance / الدليل والقبول.** `shell.app-main-menu`, `windows.app-and-window-identity`. `SHELL-01`: قارن تسميتين ومجموعتي أوامر بعد تبديل التطبيق؛ افحص أيضًا تطبيقًا يبقى نشطًا بلا نافذة إذا كانت سياسته تسمح. / Compare app names and command sets on activation; separately observe a supported no-window case.

## G27-02 — Current shell behavior (partial)

- `g27-02.glyph-restraint`: The September review reports fewer automatic menu glyphs than Tahoe, with explicitly added third-party glyphs potentially retained.

Candidate Linux contract: Keep active-app command identity independent of icons and use a restrained candidate glyph policy. No global menu extraction promise for apps lacking an export protocol.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-17 — Control microstates (partial)

- `g27-17.menu-validation`: AppKit validates menu items after the delegate update callback; incremental population is available for slow menus. Independent Linux candidate: Build snapshot then validate command state and target again before dispatch; reject stale results.
- `g27-17.menu-state`: Menu-bar commands, context actions and pop-up choices have different scopes; checkmarks may convey current formatting choices. Independent Linux candidate: Keep checked, highlighted, enabled and focus independent; preserve actual command identity across locale changes.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-bar-order`: macOS menu order is app name, File, Edit, Format, View, app-specific menus, Window and Help; Apple menu is first on the leading side and menu bar extras occupy the trailing side.
- `g27-20.app-menu-structure`: The active app name is bold. The app menu begins with About, followed by a separator, Settings and app-level commands, then Services, Hide, Hide Others, Show All and Quit in the documented order.
- `g27-20.file-view-window-menus`: File manages documents and Close; View customizes window appearance; Window navigates/manages windows. Provide a Window menu even for a single-window app and include Minimize and Zoom for Full Keyboard Access.
- `g27-20.menu-command-visibility`: Keep the same menu-item set visible; disable unavailable actions instead of hiding them. Preserve standard keyboard equivalents and expose app commands in the menu bar even when also available elsewhere.
- `g27-20.menu-icon-visibility`: NSMenuItem image visibility defaults to automatic, where AppKit considers system configuration; explicit hidden and visible modes exist. Do not hard-code all menu icons hidden or visible. Use familiar icons consistently within logical groups.
- `g27-20.menu-item-state`: Menu items have independent enabled, hidden, checked/mixed, highlighted, badge, section-header, submenu, alternate and key-equivalent state. Automatic key-equivalent localization and mirroring are available.
- `g27-20.menu-validation-lifecycle`: NSMenuDelegate receives menuNeedsUpdate before display; item validation follows. Menu open/close, highlight and key-equivalent events are separate; slow menus can update incrementally. Revalidate the command target before dispatch.
- `g27-20.rtl-key-equivalents`: NSMenuItem supports automatic key-equivalent localization and mirroring when interface direction changes. Test Arabic keyboard layouts and logical shortcut meaning instead of mirroring glyphs blindly.
- `g27-20.dynamic-menu-alternates`: Modifier-key alternates are hidden by default and are best used for advanced shortcuts in menu-bar menus. They must never be the only way to perform an action; one modifier is preferred.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-menu`: Secondary-clicking an app icon opens system and custom Dock menu items. System items vary with app open state; custom actions should also be available in menu bar or app UI. applicationDockMenu supplies the app menu.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
