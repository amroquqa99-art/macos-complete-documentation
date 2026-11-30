# `fs.copy` — Copy

**السلوك الموثّق / Documented behavior.** النسخ ينتج نسخة مستقلة؛ التقدم والحجم يختلفان حسب المصدر والوجهة. / Copies are independent; progress and timing vary.

**رصد مرجعي / Reference fixture.** انسخ ملفًا صغيرًا وكمية أكبر وسجّل النتيجة والاختلاف في زمن الإجراء. / Copy a small file and a larger set; record outcome and timing differences.

**الأدلة / Evidence:** `fs.filemanager`, `fs.trash`. [سجل الأدلة / Registry](../SOURCES.json).
