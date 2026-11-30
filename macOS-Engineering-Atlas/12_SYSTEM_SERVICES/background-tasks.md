# `service.background-tasks` — Background Tasks

**السلوك الموثّق / Documented behavior.** Apple يصف إطار عمل للمهام الخلفية بشرط طاقة/شبكة. لا تعمّم التوقيت على مهام النظام. / Framework conditions don't imply system task scheduling.

**رصد مرجعي / Reference fixture.** راقب مهمة اختبارية تنتهي عند فقد الشبكة. / Watch a test task end when network access is lost.

**الأدلة / Evidence:** `service.bg-framework`. [سجل الأدلة / Registry](../SOURCES.json).
