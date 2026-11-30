# `edge.empty-state` — Empty State

**السلوك الموثّق / Documented behavior.** قد تتشابه قائمة فارغة وبحث بلا نتائج وتعذر شبكة بصريًا، لكنها أسباب تحتاج رسائل مختلفة. / Empty collection, no results and network failure represent distinct states despite shared presentation APIs.

**رصد مرجعي / Reference fixture.** استخدم بيانات ثابتة لإنتاج الحالات الثلاث وافحص النص وإجراء الخروج وترتيب التركيز. / Create all three states and compare message, exit action and focus order.

**الأدلة / Evidence:** `edge.empty-view`. [سجل الأدلة / Registry](../SOURCES.json).
