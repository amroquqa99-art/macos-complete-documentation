# `fs.finder-search` — Finder Search

**السلوك الموثّق / Documented behavior.** Spotlight يوفر `NSMetadataQuery` كواجهة استعلام؛ ترتيب نتائج الواجهة لا يشتق من هذا العقد. / Spotlight offers a query API; UI ranking is separate.

**رصد مرجعي / Reference fixture.** ابحث بنص مطابق ثم بسمة وسجّل المجموعة والترتيب كملاحظتين منفصلتين. / Search by exact text then by attribute; record result set and order as separate observations.

**الأدلة / Evidence:** `fs.metadataquery`, `spotlight.actions`, `finder.views`. [سجل الأدلة / Registry](../SOURCES.json).
