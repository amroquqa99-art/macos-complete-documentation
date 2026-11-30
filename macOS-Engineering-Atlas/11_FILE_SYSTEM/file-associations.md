# `fs.file-associations` — File Associations

**السلوك الموثّق / Documented behavior.** `NSWorkspace.open(_:)` يفتح موقعًا ويُرجّع نجاحًا أو فشلًا؛ التطبيق الافتراضي يتبع Launch Services. / Open reports success; default-app resolution is separate.

**رصد مرجعي / Reference fixture.** غيّر التطبيق الافتراضي لملف اختباري، ثم أعد التعيين. لا تفترض سلوك ملفات غير مثبتة. / Change the default app for a test file, then reset; do not infer behavior for absent types.

**الأدلة / Evidence:** `fs.open`, `fs.bundle`. [سجل الأدلة / Registry](../SOURCES.json).
