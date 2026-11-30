# `sound.notifications` — Notifications

**السلوك الموثّق / Documented behavior.** الإعداد Play sound for notification مستقل عن موضع الـbanner، ويتأثر التسليم بسياسة التطبيق وFocus. / Per-app sound and visual presentation differ; Focus can affect delivery.

**رصد مرجعي / Reference fixture.** ثبّت Focus ونوع التنبيه، وبدّل صوت التطبيق وقارن التسجيل والواجهة مستقلين. / Hold Focus and style fixed; compare audio and visual delivery separately.

**الأدلة / Evidence:** `sound.notification`, `service.focus-silence`. [سجل الأدلة / Registry](../SOURCES.json).
