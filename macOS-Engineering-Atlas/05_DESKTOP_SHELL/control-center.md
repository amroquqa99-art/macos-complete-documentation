# `shell.control-center` — Control Center

**Contract / العقد.** من شريط القوائم، حرّك منزلقًا لتعديل قيمة، واضغط الأيقونة للتبديل حيث ينطبق، أو افتح عنصرًا أو سهمه لخيارات إضافية. `Edit Controls` يضيف العناصر ويزيلها ويرتّبها ويغيّر حجمها عند الدعم؛ يمكن نسخ بعض العناصر إلى شريط القوائم. / Sliders, toggles and drill-down rows are distinct actions. Edit mode changes layout; supported items can have a menu-bar copy.

**State and boundaries / الحالة والحدود.** افصل حالة الخدمة عن ترتيب لوحة التحكم. موضع عرض مؤشر الخصوصية وحقل التطبيقات موثقان؛ الدليل يذكر نقطة مرئية واحدة، ولا يثبت جدول أولوية كامل. / Service state is separate from layout. Apple documents one displayed privacy dot and a possible app-details field, not a complete priority table.

**Evidence and acceptance / الدليل والقبول.** `shell.control-interaction`, `shell.control-privacy`. `SHELL-03`: بدّل عنصرًا منخفض الأثر ثم قارنه بحالته من مدخل آخر، واختبر التخصيص دون افتراض تغيّر حالة الخدمة. / Cross-check one harmless control and validate edit operations independently. Geometry, timing and error-state rendering are unmeasured.

## G27-02 — Current shell behavior (partial)

- `g27-02.edit-layout`: Edit Controls allows drag-and-drop addition and removal of controls; available controls include connectivity, display and audio settings.
- `g27-02.privacy-indicators`: A green camera or orange microphone indicator appears near Control Center when the corresponding sensor is in use; no simultaneous-sensor priority inferred.

Candidate Linux contract: Control layout must not change service values. Use service-confirmed state and explicit pending/error states. Indicators must come from trusted sensor-use sources, not simulated permission status.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-17 — Control microstates (partial)

- `g27-17.continuous`: Action events can be configured for mouse down, up, drag or periodic tracking; continuous delivery is configurable. Independent Linux candidate: Do not use button exactly-once policy for sliders; separate preview, commit and service acknowledgement; coalesce expensive updates.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.control-center-customization`: Users can add, remove, reorder and resize supported Control Center modules; pin selected controls to the menu bar. Module inventory includes AirDrop, Wi-Fi, Focus, Sound, Now Playing, Battery, Accessibility and Fast User Switching.
- `g27-21.control-center-privacy-indicators`: Menu-bar privacy indicators: orange microphone, green camera, purple system-audio recording and location arrow. Only one privacy dot appears at a time; Control Center can identify apps using sensors.
- `g27-21.control-widgets`: On Mac, apps can offer controls users place in Control Center or as menu-bar items. Controls are button/toggle actions; ControlCenter APIs expose configured controls and reload/update behavior.
- `g27-21.notification-interruption-levels`: Passive enters the list without screen wake/sound; active presents immediately; timeSensitive can break through Focus/summary if user allows; critical bypasses mute/Do Not Disturb and requires approved entitlement.
- `g27-21.system-ui-integration-boundary`: Public APIs customize app integrations (Dock tile/menu, Control widgets, notification content/actions, Spotlight indexing), not the complete system Dock/Control Center/Notification Center/Spotlight UI. Exact shell geometry requires native reference captures.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.

## G27-24 — Security and privacy evidence

- `g27-24.privacy-indicator-state`: Orange denotes microphone use, green camera use, purple system-audio recording, and an arrow location use. Only one privacy dot is shown at a time; Control Center may attribute active use to apps. **Sources:** [g27-24.privacy-indicators-27](https://support.apple.com/en-ca/guide/mac-help/mchl50f94f8f/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
