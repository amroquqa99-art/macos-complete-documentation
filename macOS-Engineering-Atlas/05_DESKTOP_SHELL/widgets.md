# `shell.widgets` — Widgets

**Contract / العقد.** سطح المكتب وNotification Center وجهتان منفصلتان. في سطح المكتب يدعم المعرض الإسناد التلقائي أو السحب؛ في المركز يمكن تغيير ترتيب العناصر رأسيًا. بعض Widgets توفر خيارات بالحجم أو البيانات. / Desktop and Notification Center have separate placement models; gallery controls differ by host and widget.

**Dependencies / التبعيات.** Widgets الخاصة بـiPhone تتطلب iOS 17 أو أحدث، نفس Apple Account، والقرب أو نفس Wi-Fi مع الإعداد المناسب. قد يتطلب إجراء فتح التطبيق على الهاتف. / iPhone widgets require a supported phone, shared account and proximity or Wi-Fi; interaction can be handed off to the phone.

**Evidence and acceptance / الدليل والقبول.** `shell.widget-placements`, `apple.shell.widgets`. `SHELL-05`: أضف Widget للوجهتين، أعد ترتيبها واحذفها، وسجّل الإجراء عند عدم وجود التطبيق المقابل على Mac. / Exercise both hosts and inspect fallback for phone-only interaction. Refresh cadence and geometry are unknown.
