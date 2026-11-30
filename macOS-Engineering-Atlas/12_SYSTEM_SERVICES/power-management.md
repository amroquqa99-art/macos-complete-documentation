# `service.power-management` — Power Management

**السلوك الموثّق / Documented behavior.** خيارات الخمول والطاقة تؤثر في بدء الحفظ والقفل. لا تُنسب سياسة thermal إلى هذا المستند. / Idle and power settings affect saver/lock policies; no thermal claims.

**رصد مرجعي / Reference fixture.** ثبّت مهلة اختبارية وقارن بدء الحفظ مع/بدون قفل. / Set a test idle timeout and compare saver start with and without lock.

**الأدلة / Evidence:** `shell.saver-lifecycle`, `ax.zoom-options`, `shell.lock-unlock`. [سجل الأدلة / Registry](../SOURCES.json).
