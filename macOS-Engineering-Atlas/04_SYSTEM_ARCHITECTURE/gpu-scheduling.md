# `arch.gpu-scheduling` — GPU Scheduling

**السلوك الموثّق / Documented behavior.** Metal يمنح وصولاً مباشرًا إلى GPU؛ سياسة الجدولة داخل النظام غير موثقة هنا. / GPU access is documented; internal scheduling is not.

**رصد مرجعي / Reference fixture.** قِس زمن إطار عرض حقيقي قبل نسبته للجدولة. / Measure real frame timing before attributing scheduling.

**الأدلة / Evidence:** `arch.metal-scope`, `arch.metal-scope`. [سجل الأدلة / Registry](../SOURCES.json).
