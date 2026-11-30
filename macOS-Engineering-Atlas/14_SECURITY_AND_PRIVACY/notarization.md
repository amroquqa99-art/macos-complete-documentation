# `security.notarization` — Notarization

**السلوك الموثّق / Documented behavior.** خدمة Apple تفحص البرمجيات المعروضة وتصدر تذكرة عند نجاح الفحص؛ قد تُلغى لاحقًا ولا تستبدل التوقيع. / Apple scans submissions and can issue or later revoke a ticket; that does not replace signing.

**رصد مرجعي / Reference fixture.** سجّل معلومات التذكرة المتاحة لبناء اختباري معروف دون استنتاج حكم على جميع إصداراته. / Record available ticket evidence for a known test build without generalizing to other releases.

**الأدلة / Evidence:** `security.malware-defense`. [سجل الأدلة / Registry](../SOURCES.json).
