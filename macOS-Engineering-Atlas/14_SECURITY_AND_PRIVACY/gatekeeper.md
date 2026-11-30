# `security.gatekeeper` — Gatekeeper

**السلوك الموثّق / Documented behavior.** يتحقق Gatekeeper من الثقة ببرنامج منزّل، ويمكن أن يختلف قرار الإطلاق عن سلامة التوقيع وحدها. / Gatekeeper evaluates downloaded software; launch policy is distinct from checking signature integrity.

**رصد مرجعي / Reference fixture.** سجّل أول فتح لنسخة موثوقة موزّعة عبر القناة المقصودة وألغِ المطالبة إن ظهرت. / Use a trusted app obtained through its intended distribution channel and capture the first-open decision or cancellation.

**الأدلة / Evidence:** `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).
