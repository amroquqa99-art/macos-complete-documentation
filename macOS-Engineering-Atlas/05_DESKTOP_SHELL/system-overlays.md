# `shell.system-overlays` — System overlays

**Scoped example / المثال الموثق:** لوحة Accessibility Shortcuts. `Option-Command-F5` يظهر اللوحة عند ضبط عدة ميزات؛ مع ميزة واحدة يبدّلها مباشرة دون إظهارها. يمكن إغلاق اللوحة بالنقر خارجها. / The Accessibility Shortcuts panel is a scoped example: a single configured feature toggles directly; multiple features expose a panel that can be dismissed by clicking outside.

**Boundaries / الحدود.** لا توجد قاعدة موحدة مثبتة لطول بقاء overlays أو أولويتها. هندسة HUD للصوت والسطوع على `26B131` ليست مقاسة. / Do not generalize timing or z-order to other overlays; volume and brightness HUD geometry remains unmeasured.

**Evidence and acceptance / الدليل والقبول.** `shell.overlay-shortcut-branch`. `SHELL-17`: قارن اختيار ميزة واحدة مع اختيار ميزتين، ثم افحص إغلاق اللوحة وحالة كل ميزة. / Exercise both configuration branches and distinguish dismissal from a toggle.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.control-center-privacy-indicators`: Menu-bar privacy indicators: orange microphone, green camera, purple system-audio recording and location arrow. Only one privacy dot appears at a time; Control Center can identify apps using sensors.
- `g27-21.notification-settings-privacy`: Previews have Always, When Unlocked and Never modes. Delivery can be paused/allowed during display sleep, lock screen and screen mirroring/sharing; per-app style can target Desktop, Notification Center or Lock Screen, Temporary or Persistent.
- `g27-21.notification-presentation`: Foreground app presentation is selected by UNUserNotificationCenterDelegate. Options include banner, list, badge and sound; the alert presentation option is deprecated—use banner and list.
- `g27-21.notification-interruption-levels`: Passive enters the list without screen wake/sound; active presents immediately; timeSensitive can break through Focus/summary if user allows; critical bypasses mute/Do Not Disturb and requires approved entitlement.
- `g27-21.notification-grouping-summaries`: threadIdentifier groups related notifications; categoryIdentifier selects actions; relevanceScore helps choose summary feature; summaryArgument adds context. Apple Intelligence can summarize long/stacked notifications and Reduce Interruptions Focus prioritizes likely-urgent items.
- `g27-21.siri-ai-capability-gate`: Siri AI beta on macOS 27 requires an Apple Intelligence-capable Mac (M1 or later, or MacBook Neo A18 Pro), matching device/Siri language and an eligible Apple Account region. It adds personal-context understanding, onscreen awareness and app actions.
- `g27-21.siri-ai-language-matrix`: Apple Intelligence lists 15 supported languages; Siri AI beta starts with English, French, Japanese, Korean, Portuguese and Spanish. Arabic is absent from both published lists; keep Arabic UI localization separate from Siri AI capability.
- `g27-21.notification-summary-language-gate`: Notification summaries and Reduce Interruptions depend on Apple Intelligence being available for the device language and region; show an unavailable/disabled state when unsupported rather than rendering a functioning summary.
- `g27-21.live-activities-mac-future`: Mac can mirror Live Activities from a nearby iPhone; creating Live Activities for Mac apps requires macOS 27.3 or later. This is outside the inherited macOS 27.2.1 / 26B131 baseline and must be a deferred version-gated feature.
- `g27-21.system-ui-integration-boundary`: Public APIs customize app integrations (Dock tile/menu, Control widgets, notification content/actions, Spotlight indexing), not the complete system Dock/Control Center/Notification Center/Spotlight UI. Exact shell geometry requires native reference captures.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
