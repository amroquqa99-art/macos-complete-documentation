# `service.launch-services` — Launch Services

**السلوك الموثّق / Documented behavior.** فتح موقع عبر `NSWorkspace.open(_:)` يبلغ نجاحًا أو فشلًا؛ ربط نوع الملف بتطبيق له مسار إعدادات منفصل. / Open reports success; binding resolution is separate.

**رصد مرجعي / Reference fixture.** قارِن فتح أنواع ملفات بدائل وتعلم الأخطاء. / Open alternate file types and record resolution failures explicitly.

**الأدلة / Evidence:** `shell.app-entry-points`, `fs.trash`, `fs.open`. [سجل الأدلة / Registry](../SOURCES.json).
