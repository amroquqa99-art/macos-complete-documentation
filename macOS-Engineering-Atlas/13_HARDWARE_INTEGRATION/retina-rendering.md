# `hw.retina-rendering` — Retina Rendering

**السلوك الموثّق / Documented behavior.** AppKit يوفّر مقياس المخزن والتحويل بين الإحداثيات؛ اسم Retina لا يحدّد مخزن كل نافذة. / Use AppKit conversions rather than deriving actual backing from branding.

**رصد مرجعي / Reference fixture.** انقل نافذة اختبار بين شاشتين مختلفتي المقياس وسجّل تحويل نفس المستطيل. / Move one fixture between outputs and compare backing conversions.

**الأدلة / Evidence:** `hw.backing-scale`. [سجل الأدلة / Registry](../SOURCES.json).
