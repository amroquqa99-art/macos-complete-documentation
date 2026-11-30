# ترجمة سطح المكتب إلى Linux / Linux desktop shell translation

`INFERRED` — تصنيفات مقترحة حسب المضيف، لا نتائج توافق. / Proposed integration classes, not compatibility results.

| Surface | Candidate / الخيار | Boundary / الحد |
|---|---|---|
| Menu bar and application menus | `shell` + optional `framework` | Per-app menus require app/toolkit participation. The shell owns session commands; a global export is not guaranteed for every app. / فصل قوائم التطبيقات عن أوامر الجلسة. |
| Status items | `shell`, using [`StatusNotifierItem`](https://specifications.freedesktop.org/status-notifier-item/latest-single/) where the host supports it | Registration and presentation are different; retain a fallback when no host renders the item. / لا يضمن التسجيل ظهور العنصر. |
| Control Center | `shell` + capability-specific `service` | Let the service own values and permissions. Reflect unavailable devices and confirmed updates rather than optimistic persisted UI state. / مصدر الحقيقة هو الخدمة، لا ترتيب عناصر الواجهة. |
| Notification Center | `shell` + [`Desktop Notifications`](https://specifications.freedesktop.org/notification/latest-single/) | Query advertised capabilities before offering actions; `ActionInvoked` and `NotificationClosed` are distinct events. History, grouping and Focus policy belong to the host. / افصل طبقة النقل عن سجل الإشعارات وسياسة التجميع. |
| Widgets, stacks, wallpaper | `extension` or `standalone` where supported | Use host-owned placement and file grouping without moves. Custom media may be local; Apple phone widget parity depends on Apple-specific services. / وسائط محلية مع فصل مواضع العرض عن الملفات. |
| Dock tiles, badges, launcher | `shell` and app adapters | Use stable app/window IDs. No common app badge or foreign-window thumbnail contract is inferred. / هوية النافذة منفصلة عن التطبيق والشارة. |
| Hot corners, cursor and screen saver | `shell` or `compositor` | Edge input and visual feedback depend on host. Use session lock authority for locking rather than treating a saver as an authentication boundary. / افصل المؤثر البصري عن سلطة قفل الجلسة. |
| Context menus | `direct` in owning toolkit | Resolve target, available actions and placement separately; do not assume global app commands. / حدّد الهدف والإجراءات والموضع. |
| Lock, login and system overlays | `shell` + session/login `service`; hardware unlock may be `exclusive` | Use the selected host's locker and display manager for authentication. An overlay may expose availability and state without owning either account authentication or the underlying service. / تعتمد المصادقة على مدير الدخول؛ تفصل الطبقة المرئية عن سلطة الحالة. |
