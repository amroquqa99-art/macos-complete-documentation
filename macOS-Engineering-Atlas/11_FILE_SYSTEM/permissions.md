# `fs.permissions` — Permissions

**السلوك الموثّق / Documented behavior.** العناصر المقفلة تتطلب تأكيدًا قبل النقل إلى Trash، وقد تلزم صلاحيات إدارية. / Locked items require confirmation and possibly admin credentials.

**رصد مرجعي / Reference fixture.** استخدم حسابًا اختباريًا وقارن عنصرَين مقفول ومفتوح دون تغيير صلاحيات حقيقية دائمة. / Using a test account, compare locked and unlocked items without making permanent permission changes.

**الأدلة / Evidence:** `fs.hierarchy`, `fs.trash`. [سجل الأدلة / Registry](../SOURCES.json).
