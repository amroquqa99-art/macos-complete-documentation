# `edge.invalid-drop` — Invalid Drop

**السلوك الموثّق / Documented behavior.** يحدد مقصد السحب العملية المتاحة؛ العرض المرئي في مسار الرفض يحتاج رصدًا. / The destination determines accepted drag operations; rejection visuals need capture.

**رصد مرجعي / Reference fixture.** اسحب عنصرًا اصطناعيًا إلى مقصد يقبل نوعه ثم إلى مقصد يرفضه؛ تحقق من عدم تغيير البيانات عند الرفض. / Compare accepting and rejecting targets and check that rejection leaves data unchanged.

**الأدلة / Evidence:** `motion.drag-destination`, `windows.drag-handoff`. [سجل الأدلة / Registry](../SOURCES.json).
