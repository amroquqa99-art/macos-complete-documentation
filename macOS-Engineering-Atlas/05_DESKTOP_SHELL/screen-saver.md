# `shell.screen-saver` — Screen Saver

**Contract / العقد.** يبدأ Screen Saver بعد خمول مضبوط إذا لم تكن الشاشة مطفأة، أو بإجراء زاوية مخصّصة. ضغط مفتاح أو تحريك المؤشر يوقفه؛ إعداد طلب كلمة مرور منفصل عن إيقاف العرض. / Idle or configured hot-corner entry, with input to exit; password enforcement is separate.

**Boundaries / الحدود.** فصل `display off` و`screen saver` و`locked session` يمنع خلط الرسم بالمصادقة. إعداد خلفية aerial قد يربط مشهد الخلفية بعارض الحفظ. / Separate display power, saver rendering and lock state.

**Evidence and acceptance / الدليل والقبول.** `shell.saver-lifecycle`, `shell.wallpaper-kinds`. `SHELL-12`: قارن الخمول وحافة مخصصة مع إعداد قفل ثابت؛ سجّل الانتقال وطلب المصادقة كلًا على حدة. / Record entry, activity and lock behavior as separate observations.
