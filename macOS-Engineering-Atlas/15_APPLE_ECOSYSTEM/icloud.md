# `ecosystem.icloud` — iCloud

**السلوك الموثّق / Documented behavior.** تتباين المزامنة باختلاف الخدمة. لا تساوِ توفر ملف في واجهة Drive مع بقائه محليًا أو مزامنته. / Sync and offline availability are feature-specific and distinct.

**رصد مرجعي / Reference fixture.** سجّل حالة مزامنة ملف اصطناعي على جهازين مع تعطيل الاتصال مؤقتًا. / Observe an isolated synthetic file and reconnection behavior.

**الأدلة / Evidence:** `ecosystem.icloud-services`, `fs.icloud`. [سجل الأدلة / Registry](../SOURCES.json).
