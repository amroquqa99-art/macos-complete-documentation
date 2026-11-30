# `hw.shutdown` — Shutdown

**السلوك الموثّق / Documented behavior.** Shut Down يعرض مسارًا اعتياديًا وقد يضم خيار Reopen windows؛ الإطفاء القسري مسار خطأ مختلف. / Normal shutdown and forced power-off differ; window reopening is separately configured.

**رصد مرجعي / Reference fixture.** افحص حوار التأكيد والإلغاء قبل استخدام جلسة اختبار للإطفاء العادي فقط. / Verify dialog and cancel first; use only normal shutdown for the test run.

**الأدلة / Evidence:** `hw.power-transitions`. [سجل الأدلة / Registry](../SOURCES.json).
