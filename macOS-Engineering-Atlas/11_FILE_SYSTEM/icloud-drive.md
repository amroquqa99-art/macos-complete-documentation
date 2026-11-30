# `fs.icloud-drive` — iCloud Drive

**السلوك الموثّق / Documented behavior.** iCloud Drive يتطلّم نفس Apple Account؛ الأجهزة التي أوقفت المزامنة لا تُحدَّث. / iCloud Drive requires the same Apple Account; disabled devices don't sync.

**رصد مرجعي / Reference fixture.** سجّل حالة المزامنة وتأثير إيقافها على ملف اختباري دون بيانات شخصية. / Record sync state and the effect of disabling sync on a test file with no personal data.

**الأدلة / Evidence:** `fs.icloud`, `fs.trash`. [سجل الأدلة / Registry](../SOURCES.json).
