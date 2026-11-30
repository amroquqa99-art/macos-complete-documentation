# `shell.notification-center` — Notification Center

**Contract / العقد.** يظهر التنبيه كـ banner أو تُراجع الإشعارات من المركز. يُفتح بالنقر على التاريخ والوقت أو بالسحب لليسار بإصبعين من حافة لوحة اللمس اليمنى؛ يدعم تجميع إشعارات التطبيق وتوسيع المجموعة وتنفيذ الأفعال التي يوفرها الإشعار ومسحها. / Date/time and a two-finger trackpad edge gesture open the center; it groups by app and exposes available actions and clearing.

**State and boundaries / الحالة والحدود.** عمر الـbanner، وجود الإشعار في المركز، وحالة الفعل مستقلة. اجمع خط أساس بإشعارات اختبار، ولا تعمّم مدد الاختفاء أو تأثير Focus على كل تطبيق. / Track banner, retained item and action independently; do not infer universal timing or Focus policy.

**Evidence and acceptance / الدليل والقبول.** `shell.notification-actions`. `SHELL-04`: أنشئ إشعارين من تطبيق وآخر من تطبيق ثانٍ، وسجّل التوسيع والرد أو المسح في كل مجموعة. / Compare expansion and per-item or per-app actions with controlled notifications; test keyboard and VoiceOver separately.
