# `hw.battery-management` — Battery Management

**السلوك الموثّق / Documented behavior.** Battery Health يعرض حالة البطارية وقد يبيّن السعة القصوى؛ لا تساوِ النسبة بالسعة الفيزيائية. / Battery state and maximum capacity are distinct.

**رصد مرجعي / Reference fixture.** قارن النسبة والحالة من واجهة الاختبار دون إخضاع البطارية لدورات إضافية. / Record charge and health independently during normal use.

**الأدلة / Evidence:** `hw.battery`. [سجل الأدلة / Registry](../SOURCES.json).
