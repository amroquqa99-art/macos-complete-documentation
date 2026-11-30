# `window.drag` — Moving a window

**Scope / النطاق:** window movement, not dragging a file / تحريك نافذة لا سحب ملف.

| Aspect | العربية / English |
|---|---|
| Input | في `performDrag(with:)` يفحص التطبيق حدث الضغط الأصلي ثم يمرّره إلى Window Server؛ يعود الاستدعاء فورًا وقد لا يصل mouse-up للتطبيق. / Hand off the original mouse-down; return is immediate and mouse-up is not guaranteed. |
| Relations | يسمح التسليم بمشاركة النافذة في تبديل Spaces؛ سلوك Fill أو التبليط أو Mission Control عند الحافة يتبع مسارًا وإعدادًا منفصلين. / Handoff enables system participation; edge outcomes depend on distinct paths and settings. |
| Edge | لا تعتمد على mouse-up داخل التطبيق لتفريغ حالة السحب؛ قارن انفصال الشاشة وتداخل الحواف. / Do not rely on a client-side mouse-up; capture output loss and competing edge actions. |
| Translation | استخدم مسار move الذي يديره compositor؛ افصل معاينة هدف التبليط عن تثبيته. / Use compositor-managed movement and separate preview from layout commit. |
| Verification | `WIN-17`: سجّل وقت التسليم وأحداث التطبيق ووجهة النافذة عند السحب العادي وعند حافة مفعّلة. / Log handoff, client event stream and settled destination. |

**Evidence / الدليل:** `windows.drag-handoff`, `windows.tile-entry`; cancellation timing remains `UNKNOWN` / توقيت الإلغاء مجهول.
