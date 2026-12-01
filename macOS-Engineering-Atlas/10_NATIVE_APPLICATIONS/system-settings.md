# `app.system-settings` — System Settings

| Fields | العربية / English |
|---|---|
| 1–4: identity, purpose, location | `app.system-settings`؛ تطبيق إعدادات النظام، منفصل عن Settings في قائمة كل تطبيق. / System configuration app, distinct from each app’s Settings menu. |
| 5: history | فرق System Preferences والإصدارات السابقة يحتاج مقارنة مستقلة. / System Preferences era comparison pending. |
| 6–9: visual, geometry, material, layering | شريط جانبي يختار مجموعة، ومنطقة خيارات. الأبعاد والمواد وترتيب التركيب `UNKNOWN`. / Sidebar selects a pane with options; geometry and materials unknown. |
| 10–12: states, triggers, transitions | النموذج الوصفي: فتح التطبيق، تحديد مجموعة، تغيير قيمة، إظهار المساعدة حيث توجد. الشارة قد تدل على إجراء مطلوب مثل إكمال iCloud (`settings.navigation`). / Open app, select pane, edit option, show available help. A badge can signal pending action such as incomplete iCloud setup. |
| 13–14: input, output | مثال موثق: `Desktop & Dock > Magnification` ثم تحويم على أيقونة؛ افصل تعديل القيمة عن الأثر الخارجي. / Example: `Desktop & Dock > Magnification`, then hover over an icon; distinguish editing from downstream effect. |
| 15–16: motion, sound | الانتقال بين المجموعات وأصوات النظام الخاصة بالخيارات `UNKNOWN`. / Pane-transition timing and settings-specific audio unknown. |
| 17–18: dependencies, relations | `shell.dock`, `ecosystem.icloud`, `security.app-permissions`, `ax.reduced-motion`. واجهة الإعداد ليست مالك تنفيذ كل خدمة. / Pane UI is separate from the services whose settings it exposes. |
| 19: public APIs | لا عقد عام موثق هنا للتلاعب العابر بالتطبيقات في هذه القيم. / No cross-app setting-manipulation API established here. |
| 20–23: edge cases, preferences, accessibility, variants | الخيارات تتغير حسب الجهاز والتطبيقات المثبتة. اختبر حساباً قياسياً مقابل مدير، وإعداداً مداراً، والتنقل بـ VoiceOver؛ الحالة الفعلية غير مرصودة. / Options vary with Mac and installed apps. Capture standard/admin, managed options and VoiceOver traversal separately. |
| 24–25: implementation | اقتراح: يعلن موفّر كل صفحة إمكانية العرض وحالة الخيار ونتيجة الكتابة؛ لا تعرض نجاحاً قبل تأكيد المالك. / Candidate: each pane provider reports availability, current state and write outcome; await acknowledgement. |
| 26–29: evidence, tests, acceptance, sources | `apple.settings.guide`, `apple.dock.settings`. سجّل قيمة التكبير، غيّرها وافحص الأثر، ثم استعد القيمة؛ تحقّق من بقاء الإعدادات غير المرتبطة مستقلة. / Record magnification, change, observe and restore; ensure unrelated settings are unaffected. |
| 30–32: confidence, unknowns, limits | `VERIFIED_OFFICIAL` للتنقل والأمثلة، `UNKNOWN` لجرد المجموعات الكامل والافتراضات والسياسات وتوقيت كتابة التفضيلات. / Official for documented navigation; complete panes, defaults, policy and persistence timing unverified. |

## G27-09 — Settings contracts (partial)

- `g27-09.auto-appearance`: Automatic appearance uses the Night Shift schedule or sunrise/sunset if absent, and waits for at least one minute of inactivity before changing.
- `g27-09.gsettings-binding`: GSettings property bindings can synchronize values and bind widget sensitivity to key writability.
- `g27-09.gsettings-observe`: A changed signal requires rereading the value; the signal requires a prior read while a handler was connected.
- `g27-09.gsettings-staged`: GSettings delayed mode stages changes in the instance until apply; revert drops pending changes, not changes already applied.
- `g27-09.gsettings-writable`: Writability notification requires querying the current writability.
- `g27-09.icon-style`: Icon/widget appearance offers default, dark, clear and tinted styles with conditional choices; Finder folder color controls change according to the selected style.
- `g27-09.scrollbar-click`: Scrollbar track clicks can page or jump to clicked position; Option-click temporarily reverses the configured choice.
- `g27-09.scrollbar-mode`: Scrollbar visibility may depend on input device, be limited to scrolling, or remain visible.
- `g27-09.sidebar-size`: Sidebar icon size offers small, medium and large and also changes sidebar text size in participating apps.

Independent Linux candidate: Separate pane navigation, local preference, requested backend value, confirmed value, hardware availability, writable state and permission. Automatic appearance waits for idle according to the guide; do not hardcode an unverified stock default. Icon/widget style, folder tint, sidebar text/icon scale and scrollbar behavior are separate settings. For GSettings connect observer before initial read, reread on notification, probe writability, avoid feedback loops and distinguish unapplied revert from compensating rollback after apply.

[Settings and service handoff](../G27_09_SETTINGS_CONTRACTS.md). Reference-build geometry, defaults and behavior remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-preferences`: Dock size, magnification, edge position (left/bottom/right), minimize effect, titlebar double-click action, minimize-to-app-icon, auto-hide, launch bounce, running indicators and suggested/recent apps are independent user preferences.
- `g27-21.control-center-customization`: Users can add, remove, reorder and resize supported Control Center modules; pin selected controls to the menu bar. Module inventory includes AirDrop, Wi-Fi, Focus, Sound, Now Playing, Battery, Accessibility and Fast User Switching.
- `g27-21.notification-settings-privacy`: Previews have Always, When Unlocked and Never modes. Delivery can be paused/allowed during display sleep, lock screen and screen mirroring/sharing; per-app style can target Desktop, Notification Center or Lock Screen, Temporary or Persistent.
- `g27-21.notification-summary-language-gate`: Notification summaries and Reduce Interruptions depend on Apple Intelligence being available for the device language and region; show an unavailable/disabled state when unsupported rather than rendering a functioning summary.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.universal-control-reconnect`: Devices must be awake and unlocked to establish a session. After setup, eligible nearby devices can automatically reconnect; Advanced settings separately control automatic reconnect, pointer/keyboard sharing and push-through at screen edges.
- `g27-22.continuity-camera-modes`: Treat webcam/microphone streaming separately from taking a photo or scanning a document into a Mac app. Wireless use requires nearby devices, Wi-Fi/Bluetooth and the same Apple Account; USB may require Trust This Computer/Allow accessory. Some microphone use cases require a stationary landscape iPhone with its screen off.
- `g27-22.airplay-receiver-authorization`: AirPlay Receiver is a distinct Mac setting. The receiver can allow the current Apple Account user, anyone on the same network or everyone; a password can be required. Discovery, authorization and an active stream are separate states.
- `g27-22.icloud-optimization-quota`: Optimize Mac Storage can keep older documents in iCloud when space is needed while retaining full local contents when space is available. If iCloud storage is full, a new document can remain on the Mac and upload when space becomes available. Third-party sync of Desktop/Documents can conflict with Apple's folder migration.

[Full feature matrix, exact image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-multiple-devices`: A Mac can be configured with more than one iPhone for Mirroring, but only one iPhone can be connected at a time. Device selection is a separate setting from notification permissions.
- `g27-22.iphone-mirroring-setup-authentication`: First connection may require the iPhone passcode and Trust This Computer/Allow accessory prompts. The user chooses Ask Every Time or Authenticate Automatically; notification permission is a separate opt-in.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
