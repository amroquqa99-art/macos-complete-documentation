# `arch.process-lifecycle` — Process Lifecycle

**السلوك الموثّق / Documented behavior.** `Process` يشغّل عملية فرعية ويتابع تنفيذها؛ `NSWorkspace` يفتح تطبيقات. لا يوثق قاتل العمليات أو أولوياتها. / Running and monitoring a subprocess is documented; killing and priority are not.

**رصد مرجعي / Reference fixture.** شغّل عملية اختبار قصيرة وسجّل الإنهاء دون عمليات دائمة. / Run a short-lived test process and record termination.

**الأدلة / Evidence:** `arch.process-scope`, `arch.workspace`. [سجل الأدلة / Registry](../SOURCES.json).
