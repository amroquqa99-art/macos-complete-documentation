# `window.stacking` — Parent-child window stacking

**Scope / النطاق:** `NSWindow.addChildWindow(_:ordered:)`, not global stacking policy / علاقة AppKit لا سياسة الترتيب العامة.

| Aspect | العربية / English |
|---|---|
| Relationship | `above` يضع التابعة مباشرة أمام الأب و`below` خلفه؛ تحتفظ العلاقة بالترتيب النسبي في عمليات الترتيب اللاحقة. / The child maintains its relative above/below order in subsequent operations. |
| Movement | تحريك الأب يحرّك التابعة؛ تحريك التابعة لا يحرّك الأب. / Position coupling is one-way. |
| Edge | Apple تطلب تجنّب الحلقات؛ السلوك عند تداخل مستويات أو عبور الشاشات غير محسوم هنا. / Avoid cycles; cross-level and cross-display interactions are not established here. |
| Translation | مثّل روابط التبعية منفصلة عن `window.z-order`؛ احسب آثار حركة الأب دون تحديث عكسي. / Model parent relationships independently of the level and only propagate parent motion down. |
| Verification | `WIN-13`: قارن الترتيب قبل وبعد تحريك كل نافذة؛ راقب التركيز بصورة مستقلة. / Compare relative order and motion; log focus separately. |

**Evidence / الدليل:** `windows.child-order` (`VERIFIED_OFFICIAL`). Motion, pixels and accessibility traversal are unmeasured / الحركة والأبعاد والتنقل المساعد غير مقاسة.
