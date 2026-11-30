# `shell.hot-corners` — Hot Corners

**Contract / العقد.** زاوية قابلة لربط إجراء مثل قفل الشاشة أو تشغيل Screen Saver أو فتح Notification Center. يمكن اشتراط مفاتيح تعديل. يسرد الدليل Quick Note كالإعداد الافتراضي للزاوية السفلية اليمنى، دون ملاحظة تثبيت نظيف هنا. / A corner can dispatch a selected action with optional modifiers; the guide lists a Quick Note default.

**Boundaries / الحدود.** العتبة ومدة البقاء وأولوية المؤشر عند التقاء الشاشات غير مقاسة. افصل استشعار الزاوية عن تنفيذ الإجراء. / Keep corner detection and action dispatch separate; dwell and cross-display arbitration are unknown.

**Evidence and acceptance / الدليل والقبول.** `shell.hot-corner-binding`. `SHELL-10`: اربط إجراء عرض قابل للعكس بمفتاح تعديل وجرّب مع المفتاح وبدونه؛ استعد الإعداد بعد الاختبار. / Compare matched and unmatched modifier paths.
