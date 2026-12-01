# `visual.selection-styles` — Selection Styles

**السلوك الموثّق / Documented scope.** Appearance يوفّر تفضيل لون تمييز النص منفصلًا عن لون عناصر التحكم. لا تعمّم على صفوف القوائم أو تركيز لوحة المفاتيح. / Text highlight is a distinct preference from control color; list selection and keyboard focus are separate.

**التحقق على البناء المرجعي / Reference fixture.** قارن تحديد النص وصف قائمة مركز وغير مركز، وسجّل القيم دون استنتاج اشتراكها في دور واحد. / Compare text and list selection before and after focus loss.

**الأدلة / Evidence:** `visual.appearance-modes`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-17 — Control microstates (partial)

- `g27-17.menu-state`: Menu-bar commands, context actions and pop-up choices have different scopes; checkmarks may convey current formatting choices. Independent Linux candidate: Keep checked, highlighted, enabled and focus independent; preserve actual command identity across locale changes.
- `g27-17.outline`: Outline views expose expansion state and may notify selection changes during mouse tracking. Independent Linux candidate: Keep stable item IDs, expansion, focus and selection distinct; cancel stale selection after removal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.
