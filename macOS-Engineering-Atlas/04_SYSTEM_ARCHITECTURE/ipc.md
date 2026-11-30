# `arch.ipc` — IPC

**السلوك الموثّق / Documented behavior.** قنوات رسائل العملية المتعددة تُبنى عبر واجهات عامة؛ مسارات Mach IPC المحددة تتطلب مصدرًا. / Public channel APIs exist; specific Mach routes need evidence.

**رصد مرجعي / Reference fixture.** اختبر غياب رسالة عند إسقاط القناة بدل افتراض التسليم. / Test absence of delivery on a dropped channel rather than assuming it.

**الأدلة / Evidence:** `arch.xpc-channel`, `arch.foundation-scope`. [سجل الأدلة / Registry](../SOURCES.json).
