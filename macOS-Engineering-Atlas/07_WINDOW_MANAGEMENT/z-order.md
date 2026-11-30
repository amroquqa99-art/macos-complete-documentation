# `window.z-order` — Z-order

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | توثيق ترتيب إطارين متداخلين وفق مستويات AppKit؛ التاريخ مؤجل. / Ordering of overlapping frames under AppKit window levels; history pending. |
| 6–9: visuals | المستوى مجموعة ترتيب؛ النوافذ العائمة أمام المستوى العادي. اختبر منطقة تداخل مُعتِمة بدل الظل لتعيين الترتيب. / A level is an ordering group; sample an opaque overlap, not a shadow. |
| 10–14: states and I/O | `orderFront` يقدّم العنصر داخل مستواه فقط. تغيير `level` يغيّر مجموعة الترتيب. / Within-level reordering and changing level are distinct. |
| 15–16: motion and sound | AppKit يذكر حركة افتراضية حسب نوع النافذة قابلة للتعديل بـ `animationBehavior`؛ المدة والصوت غير مقاسين. / Default behavior is type-dependent; no timing or audio measurement. |
| 17–19: dependencies and APIs | `window.focus`, `window.stacking`, `NSWindow.level`, `NSWindow.orderFront`. |
| 20–23: edge cases and accessibility | لا تستخدم العقد لترتيب واجهات النظام أو لافتراض تساوي Space. افحص على Space واحدة أولًا، وتحقق من عدم تغيير ترتيب التنقل تلقائيًا في التنفيذ البديل. / Start in one Space; system overlays and accessibility traversal are separate concerns. |
| 24–25: implementation | رتّب أولًا بالمستوى ثم بترتيب المجموعة. لا ترفع كل نافذة إلى مستوى جديد لمجرد تنشيطها. / Compare level, then intra-level order. |
| 26–29: evidence and acceptance | `windows.level-order`, `windows.focus-separation`. قدّم نافذة عادية فوق عادية أخرى وتحقق أن العائمة تبقى أمامهما. / Raise one normal window without overtaking an overlapping floating window. |
| 30–32: status and limits | ترتيب المستويات موثق؛ الخوارزمية الداخلية والأرقام الدقيقة للعتاد غير مستنتجة. / Public grouping documented; no private compositor algorithm inferred. |
