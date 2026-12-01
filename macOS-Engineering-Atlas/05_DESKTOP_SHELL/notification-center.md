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

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.notification-center-gestures-stacks`: Open Notification Center by clicking date/time or swiping left with two fingers from the trackpad's right edge; close by clicking desktop/date or swiping right. Notifications group into app stacks with expand/collapse, inline actions and clear.
- `g27-21.notification-center-widgets`: Widgets appear below notification stacks; users can resize, remove and interact with them. Widgets are separate from notifications and may launch the corresponding app.
- `g27-21.notification-settings-privacy`: Previews have Always, When Unlocked and Never modes. Delivery can be paused/allowed during display sleep, lock screen and screen mirroring/sharing; per-app style can target Desktop, Notification Center or Lock Screen, Temporary or Persistent.
- `g27-21.notification-permission`: Request notification authorization in context, before scheduling notifications. The first request prompts; later calls do not. Users can change authorization at any time in System Settings; query current settings before choosing behavior.
- `g27-21.notification-presentation`: Foreground app presentation is selected by UNUserNotificationCenterDelegate. Options include banner, list, badge and sound; the alert presentation option is deprecated—use banner and list.
- `g27-21.notification-interruption-levels`: Passive enters the list without screen wake/sound; active presents immediately; timeSensitive can break through Focus/summary if user allows; critical bypasses mute/Do Not Disturb and requires approved entitlement.
- `g27-21.notification-grouping-summaries`: threadIdentifier groups related notifications; categoryIdentifier selects actions; relevanceScore helps choose summary feature; summaryArgument adds context. Apple Intelligence can summarize long/stacked notifications and Reduce Interruptions Focus prioritizes likely-urgent items.
- `g27-21.notification-summary-language-gate`: Notification summaries and Reduce Interruptions depend on Apple Intelligence being available for the device language and region; show an unavailable/disabled state when unsupported rather than rendering a functioning summary.
- `g27-21.live-activities-mac-future`: Mac can mirror Live Activities from a nearby iPhone; creating Live Activities for Mac apps requires macOS 27.3 or later. This is outside the inherited macOS 27.2.1 / 26B131 baseline and must be a deferred version-gated feature.
- `g27-21.system-ui-integration-boundary`: Public APIs customize app integrations (Dock tile/menu, Control widgets, notification content/actions, Spotlight indexing), not the complete system Dock/Control Center/Notification Center/Spotlight UI. Exact shell geometry requires native reference captures.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
