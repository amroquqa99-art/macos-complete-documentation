# `hw.boot` — Boot

**السلوك الموثّق / Documented behavior.** في Apple silicon يُظهر الضغط المطوّل عند الإقلاع Startup Options. صوت الإقلاع اختياري؛ لا يثبت جاهزية جلسة المستخدم. / Apple silicon Startup Options and the optional chime are distinct observable stages.

**رصد مرجعي / Reference fixture.** سجّل بدء تشغيل عادي وظهور Options في تجربة منفصلة دون تغيير قرص الإقلاع. / Record ordinary startup and startup-options entry independently without changing the disk.

**الأدلة / Evidence:** `hw.startup-options`, `sound.chime`. [سجل الأدلة / Registry](../SOURCES.json).
