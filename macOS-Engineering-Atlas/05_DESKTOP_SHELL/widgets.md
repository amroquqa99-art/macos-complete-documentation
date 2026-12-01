# `shell.widgets` — Widgets

**Contract / العقد.** سطح المكتب وNotification Center وجهتان منفصلتان. في سطح المكتب يدعم المعرض الإسناد التلقائي أو السحب؛ في المركز يمكن تغيير ترتيب العناصر رأسيًا. بعض Widgets توفر خيارات بالحجم أو البيانات. / Desktop and Notification Center have separate placement models; gallery controls differ by host and widget.

**Dependencies / التبعيات.** Widgets الخاصة بـiPhone تتطلب iOS 17 أو أحدث، نفس Apple Account، والقرب أو نفس Wi-Fi مع الإعداد المناسب. قد يتطلب إجراء فتح التطبيق على الهاتف. / iPhone widgets require a supported phone, shared account and proximity or Wi-Fi; interaction can be handed off to the phone.

**Evidence and acceptance / الدليل والقبول.** `shell.widget-placements`, `apple.shell.widgets`. `SHELL-05`: أضف Widget للوجهتين، أعد ترتيبها واحذفها، وسجّل الإجراء عند عدم وجود التطبيق المقابل على Mac. / Exercise both hosts and inspect fallback for phone-only interaction. Refresh cadence and geometry are unknown.

## G27-03 — Current experience contracts (partial)

- `g27-03.desktop-reveal`: Wallpaper click can expose obscured desktop widgets; a setting restricts the reveal behavior to Stage Manager.
- `g27-03.edge-entry`: Date/time or a two-finger leftward edge gesture opens Notification Center; clicking the desktop dismisses it. Desktop widget editing is available through the wallpaper context menu.

Independent Linux candidate: Treat widget instance identity, provider configuration, host location, size and refresh state independently. Keep desktop placement stable across window reveal; prevent provider failure or slow refresh from blocking the shell render loop. Phone-only providers require a separately authorized integration or explicit unsupported state.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.control-widgets`: On Mac, apps can offer controls users place in Control Center or as menu-bar items. Controls are button/toggle actions; ControlCenter APIs expose configured controls and reload/update behavior.
- `g27-21.notification-center-gestures-stacks`: Open Notification Center by clicking date/time or swiping left with two fingers from the trackpad's right edge; close by clicking desktop/date or swiping right. Notifications group into app stacks with expand/collapse, inline actions and clear.
- `g27-21.notification-center-widgets`: Widgets appear below notification stacks; users can resize, remove and interact with them. Widgets are separate from notifications and may launch the corresponding app.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
