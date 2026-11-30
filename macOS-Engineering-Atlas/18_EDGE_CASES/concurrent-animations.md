# `edge.concurrent-animations` — Concurrent Animations

**السلوك الموثّق / Documented behavior.** توثّق بعض واجهات SwiftUI دمج حركات spring المتداخلة. لا يعمّم ذلك على كل تأثيرات shell. / Some SwiftUI spring APIs describe overlap behavior; this does not specify shell-wide arbitration.

**رصد مرجعي / Reference fixture.** عكّس وجهة انتقال في مثال اختبار أثناء الحركة وقارن الاستمرارية مع Reduce Motion. / Reverse a fixture transition mid-flight and compare continuity with Reduce Motion enabled.

**الأدلة / Evidence:** `motion.spring-overlap`, `motion.reduced`. [سجل الأدلة / Registry](../SOURCES.json).
