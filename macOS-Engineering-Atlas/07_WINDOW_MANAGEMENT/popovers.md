# `window.popovers` — Popovers

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | محتوى إضافي مرتبط بعنصر مرئي؛ تاريخ السلوك مؤجل. / Supplemental content anchored to an on-screen view; history pending. |
| 6–9: visuals | موضع مفضّل بالنسبة إلى مستطيل داخل العنصر، يتحرك معه. سياسة القلب قرب الحافة والأبعاد والمواد غير مقاسة. / Placement tracks an anchor rectangle; edge fallback, dimensions and material unmeasured. |
| 10–14: states and I/O | `transient` يُغلق مع معظم التفاعلات؛ `semitransient` عند التفاعل مع نافذة العنصر المرجعي؛ `applicationDefined` يترك القرار غالبًا للتطبيق. يمكن الفصل بالسحب إذا دعمه المفوّض. / Dismissal depends on behavior; delegate support is required for detachment. |
| 15–16: motion and sound | `animates` خيار؛ المدة والصوت غير مثبتين. / Animation is configurable; timing and audio unmeasured. |
| 17–19: dependencies and APIs | `NSPopover`, `show(relativeTo:of:preferredEdge:)`, `NSPopover.Behavior`, `window.focus`. |
| 20–23: edge cases and accessibility | اختبر حافة الشاشة، وزوال العنصر، وعودة التركيز بعد الإغلاق، والنقر داخل نافذة المرجع وخارجها. / Compare owner and non-owner clicks, edge placement, missing anchor and focus return. |
| 24–25: implementation | افصل حساب الموضع عن سياسة الإغلاق، وتتبّع تغيّر العنصر ما دام مرتبطًا. / Separate placement from dismissal and update geometry while attached. |
| 26–29: evidence and acceptance | `windows.popover-anchor`. حرّك العنصر وقِس ثبات الارتباط؛ كرّر اختبارات النقر لكل سياسة على حدة. / Move the anchor and test dismissal independently for each policy. |
| 30–32: status and limits | عقد AppKit الرسمي؛ السلوك البصري وحدود الشاشات على البناء غير مختبرة. / API documented; build-specific visuals and edges untested. |
