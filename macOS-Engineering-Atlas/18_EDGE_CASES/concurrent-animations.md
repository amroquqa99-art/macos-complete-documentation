# `edge.concurrent-animations` — Concurrent Animations

**السلوك الموثّق / Documented behavior.** توثّق بعض واجهات SwiftUI دمج حركات spring المتداخلة. لا يعمّم ذلك على كل تأثيرات shell. / Some SwiftUI spring APIs describe overlap behavior; this does not specify shell-wide arbitration.

**رصد مرجعي / Reference fixture.** سجّل حالة Reduce Motion الابتدائية، وعكّس وجهة انتقال في مثال اختبار أثناء الحركة، ثم شغّل تجربة منفصلة بعد تفعيل Reduce Motion وقارن الاستمرارية. أعِد الإعداد. / Record the initial Reduce Motion state, reverse a fixture transition mid-flight, then run a separate case with the setting enabled and restore it.

**الأدلة / Evidence:** `motion.spring-overlap`, `motion.reduced`. [سجل الأدلة / Registry](../SOURCES.json).
