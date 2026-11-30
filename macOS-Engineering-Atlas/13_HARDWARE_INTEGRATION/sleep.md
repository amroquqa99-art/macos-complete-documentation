# `hw.sleep` — Sleep

**السلوك الموثّق / Documented behavior.** إطفاء الشاشة وSleep وقفل الجلسة ليست حالة واحدة؛ مدد الشاشة تعتمد أيضًا على مصدر الطاقة. / Display-off, sleep and lock need separate observations and settings.

**رصد مرجعي / Reference fixture.** قارن طلب Sleep الصريح مع انتهاء مهلة الشاشة واترك إعداد القفل ثابتًا. / Compare explicit sleep with display-only idle timeout.

**الأدلة / Evidence:** `hw.sleep-policy`, `shell.saver-lifecycle`. [سجل الأدلة / Registry](../SOURCES.json).
