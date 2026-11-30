# `window.toolbar` — Window toolbar

**Scope / النطاق:** `NSToolbar` / شريط أدوات AppKit.

| Aspect | العربية / English |
|---|---|
| Placement | أعلى المحتوى وأسفل شريط العنوان أو مدمج به. / Above the content, below or integrated with the title bar. |
| State | `NSToolbarItem` يمثل عنصرًا؛ يمكن تخصيص الأدوات، ويمكن لمعرّف مشترك مزامنة العناصر والحالة بين أشرطة متعددة. / Items can be customized; a shared identifier supports synchronization. |
| Edge | قارن مساحة ضيقة وقوائم فائض وإجراءات مخفية في اختبار منفصل؛ ترتيب الاختزال غير مثبت هنا. / Test narrow widths and overflow; no collapse priority is established here. |
| Translation | احفظ المعرّفات وترتيب الإجراءات مستقلين عن طريقة العرض؛ جرّب GTK أو Qt ضمن التطبيق المالك. / Persist IDs and action order independently of presentation. |
| Verification | `WIN-16`: قارن شريطين بمعرّف مشترك وآخر مستقل، وافحص التنقل بلوحة المفاتيح بعد التخصيص. / Compare shared and independent toolbars, then check keyboard navigation. |

**Evidence / الدليل:** `windows.toolbar-items`; material, dimensions and accessibility behavior are unmeasured / المادة والأبعاد والإتاحة غير مقاسة.
