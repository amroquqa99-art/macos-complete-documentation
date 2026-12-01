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
