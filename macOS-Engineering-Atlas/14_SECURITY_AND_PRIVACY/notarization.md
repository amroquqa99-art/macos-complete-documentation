# `security.notarization` — Notarization

**السلوك الموثّق / Documented behavior.** خدمة Apple تفحص البرمجيات المعروضة خارج متجر التطبيقات وتصدر تذكرة عند نجاح الفحص، ويمكنها إصدار تذكرة إلغاء لاحقًا. / Apple scans software submitted from outside the App Store and issues a ticket when the scan succeeds; it can later issue a revocation ticket.

**استنتاج / Inference.** لا تُستبدل التوقيعات بالتذكرة: التوقيع وGatekeeper والتوثيق طبقات مختلفة في نفس الدليل. تخفيف التوثيق لا يمنع فحص التوقيع. / The ticket doesn't replace signing; the sources describe distinct layers rather than substitutes.

**رصد مرجعي / Reference fixture.** سجّل معلومات التذكرة المتاحة لبناء اختباري معروف دون استنتاج حكم على جميع إصداراته. / Record available ticket evidence for a known test build without generalizing to other releases.

**الأدلة / Evidence:** `security.malware-defense`, `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).