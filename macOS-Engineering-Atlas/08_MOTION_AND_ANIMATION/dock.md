# حركة Dock / Dock motion

هذه مراحل للرصد؛ القيم الرقمية مجهولة. / These are observation landmarks; numeric values are unknown.

| Track | Trigger | Landmarks to label / نقاط الرصد | End condition / النهاية |
|---|---|---|---|
| Reveal / إظهار | Pointer reaches configured edge, auto-hide on (`dock.visibility`) | Input timestamp → first visible change → settled frame / بدء الإدخال ثم أول تغيّر ثم الاستقرار | Dock visible / ظاهر |
| Hide / إخفاء | Dock no longer used, auto-hide on (`dock.visibility`) | Region exit candidate → first change → last visible frame / الخروج المرشح ثم أول تغيّر وآخر إطار ظاهر | Dock hidden / مخفي |
| Magnification / تكبير | Pointer crosses icon, magnification on (`dock.geometry-controls`) | Baseline → each tile's center/scale per frame → reversed path → settled baseline / خط أساس، قياسات لكل أيقونة ثم عكس المسار والاستقرار | Icons return to baseline after leaving; verify on target build / عودة الأيقونات، تُختبر على البناء المرجعي |
| Launch bounce / ارتداد | Open app with animation enabled (`dock.presentation`) | Launch request → first displacement → extrema → settle; log running indicator separately / الطلب ثم بداية الحركة والقمم والاستقرار | Evaluate visual and app states separately / قيّم الحالة البصرية وحالة التطبيق كلّاً على حدة |
| Minimize / تصغير | Minimize window with selected effect (`dock.presentation`) | Source rectangle → visible intermediate bounds → actual destination / مستطيل المصدر ثم الحدود الوسيطة والوجهة | App tile or minimized-window area, according to setting / بلاطة التطبيق أو منطقة النوافذ المصغّرة |

لكل مسار: سجّل `delay`, `duration`, `frame intervals`, `x/y`, `scale`, `opacity`, و`shadow` عندما يسمح الدليل. `rotation`, `blur`, `spring`, `easing`, تزامن الأحداث، والإلغاء تبقى `UNKNOWN` ما لم يمكن فصلها وقياسها. قارن Reduced Motion على نفس المسار.

For every track, capture delay, duration, frame intervals, position, scale, opacity and shadow where distinguishable. Rotation, blur, spring, easing, event synchronization and cancellation remain `UNKNOWN` until isolated and measured. Repeat the same input with Reduce Motion enabled.

- [Measurement protocol / بروتوكول القياس](../22_MEASUREMENTS/dock.md)
- [Design tokens / القيم التصميمية](../23_DESIGN_TOKENS/dock.json)
