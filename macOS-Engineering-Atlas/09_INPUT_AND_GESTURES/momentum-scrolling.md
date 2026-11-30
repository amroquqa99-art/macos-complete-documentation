# `input.momentum-scrolling` — Momentum Scrolling

**السلوك الموثّق / Documented behavior.** أحداث القصور تستمر بعد flick ويمكن تمييزها عبر momentumPhase عن مرحلة التماس. / Momentum events are distinguished from contact phases by AppKit.

**رصد مرجعي / Reference fixture.** سجّل الفترات والفروقات قبل وبعد رفع الأصابع واختبر توجيه الحدث أثناء تحريك المؤشر. / Log event deltas/phases before and after release and test dispatch target.

**الأدلة / Evidence:** `motion.scroll-momentum`, `motion.gesture-phase`. [سجل الأدلة / Registry](../SOURCES.json).
