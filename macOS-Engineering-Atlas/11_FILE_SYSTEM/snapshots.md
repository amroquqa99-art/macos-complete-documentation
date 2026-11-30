# `fs.snapshots` — Snapshots

**السلوك الموثّق / Documented behavior.** Time Machine ينشئ local snapshots على APFS بدورية، ويمكن استرداد إصدارات سابقة. / Local APFS snapshots are periodic Time Machine capability.

**رصد مرجعي / Reference fixture.** سجّل وجود snapshots للقرص الاختباري دون تعطيل أو حذف أي نسخة. / Record snapshots present on a test volume without disabling or deleting anything.

**الأدلة / Evidence:** `fs.timemachine`, `fs.apfs`. [سجل الأدلة / Registry](../SOURCES.json).
