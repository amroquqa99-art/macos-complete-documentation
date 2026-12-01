# `shell.notification-center` — Notification Center

**Contract / العقد.** يظهر التنبيه كـ banner أو تُراجع الإشعارات من المركز. يُفتح بالنقر على التاريخ والوقت أو بالسحب لليسار بإصبعين من حافة لوحة اللمس اليمنى؛ يدعم تجميع إشعارات التطبيق وتوسيع المجموعة وتنفيذ الأفعال التي يوفرها الإشعار ومسحها. / Date/time and a two-finger trackpad edge gesture open the center; it groups by app and exposes available actions and clearing.

**State and boundaries / الحالة والحدود.** عمر الـbanner، وجود الإشعار في المركز، وحالة الفعل مستقلة. اجمع خط أساس بإشعارات اختبار، ولا تعمّم مدد الاختفاء أو تأثير Focus على كل تطبيق. / Track banner, retained item and action independently; do not infer universal timing or Focus policy.

**Evidence and acceptance / الدليل والقبول.** `shell.notification-actions`. `SHELL-04`: أنشئ إشعارين من تطبيق وآخر من تطبيق ثانٍ، وسجّل التوسيع والرد أو المسح في كل مجموعة. / Compare expansion and per-item or per-app actions with controlled notifications; test keyboard and VoiceOver separately.

## G27-03 — Current experience contracts (partial)

- `g27-03.banner`: Notifications can be temporary or remain visible until dismissed.
- `g27-03.group-order`: Grouping by application or website orders groups by their newest notification, according to the rolling settings guide.
- `g27-03.mute`: Muted notifications suppress arrival presentation and sound; initial authorization for time-sensitive or critical notifications during Focus is separate from ordinary delivery.
- `g27-03.stack-actions`: Grouped notifications support expanding, collapsing, individual clearing and whole-stack clearing. Available actions and detail disclosure depend on the notification.

Independent Linux candidate: Separate notification identity, app identity, arrival timestamp, retained history, banner visibility, group expansion and action state. Mute must suppress arrival presentation without silently discarding history in the candidate model; Apple's retention behavior still needs testing. Never invoke an action after the originating notification has been replaced or withdrawn. Redact sensitive previews according to lock-screen policy.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.
