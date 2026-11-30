# `edge.low-battery` — Low Battery

**السلوك الموثّق / Documented behavior.** حالة البطارية واختيار Low Power Mode مفهومان منفصلان. عتبات التنبيه غير مقاسة هنا. / Battery level and Low Power Mode are separate; alert thresholds are unmeasured here.

**رصد مرجعي / Reference fixture.** عند الاستخدام العادي سجّل نسبة البطارية والمصدر والوضع وما إذا ظهر تنبيه، دون تفريغ قسري. / During normal use, log percentage, source, mode and any alert without forced discharge.

**الأدلة / Evidence:** `hw.battery`, `hw.power-modes`. [سجل الأدلة / Registry](../SOURCES.json).
