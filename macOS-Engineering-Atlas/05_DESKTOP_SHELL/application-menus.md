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
