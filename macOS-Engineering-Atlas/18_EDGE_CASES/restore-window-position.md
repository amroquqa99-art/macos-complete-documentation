# `edge.restore-window-position` — Restore Window Position

**السلوك الموثّق / Documented behavior.** تحدد هوية الاستعادة النافذة المرشحة؛ اختلاف الشاشات قد يغير الهندسة المتاحة، وخوارزمية التصحيح غير مقاسة. / Restoration identity and available display geometry are separate; frame correction is unmeasured.

**رصد مرجعي / Reference fixture.** احفظ نافذة اختبار على شاشة ثانوية وأعد فتحها بعد فصل الشاشة؛ سجّل إمكانية الوصول للشريط والعناصر. / Restore after removing the previous output and record whether title and controls remain reachable.

**الأدلة / Evidence:** `windows.restore-identity`, `windows.display-work-area`. [سجل الأدلة / Registry](../SOURCES.json).
