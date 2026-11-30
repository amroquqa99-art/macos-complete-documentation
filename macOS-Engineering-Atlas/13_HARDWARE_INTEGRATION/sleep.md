# `hw.sleep` — Sleep

**السلوك الموثّق / Documented behavior.** إطفاء الشاشة وSleep وقفل الجلسة ليست حالة واحدة؛ مدد الشاشة تعتمد أيضًا على مصدر الطاقة. / Display-off, sleep and lock need separate observations and settings.

**رصد مرجعي / Reference fixture.** قارن طلب Sleep الصريح مع انتهاء مهلة الشاشة، واترك إعداد القفل ثابتًا في كل الحالات، وأعِد مهلة الشاشة إلى قيمتها الابتدائية. / Compare explicit sleep with a display-only idle timeout, holding the lock setting constant, and restore the display timer.

**الأدلة / Evidence:** `hw.sleep-policy`, `shell.saver-lifecycle`. [سجل الأدلة / Registry](../SOURCES.json).
