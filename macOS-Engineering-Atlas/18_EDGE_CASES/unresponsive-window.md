# `edge.unresponsive-window` — Unresponsive Window

**السلوك الموثّق / Documented behavior.** Force Quit يستهدف التطبيق كله؛ الخروج الاعتيادي يتيح حفظ التغييرات. لا يُستدل من نافذة واحدة على تجمد النظام. / Force Quit targets the application; a single unresponsive window does not establish a system hang.

**رصد مرجعي / Reference fixture.** شغّل تطبيق اختبار ببيانات قابلة للتخلص، افحص استمرار استجابة تطبيق آخر، ثم قارن الخروج العادي والقسري. / In a disposable test app, verify another app stays responsive and compare normal quit with Force Quit.

**الأدلة / Evidence:** `edge.force-quit`. [سجل الأدلة / Registry](../SOURCES.json).
