# `edge.no-windows` — No Windows

**السلوك الموثّق / Documented behavior.** إغلاق آخر نافذة قد يترك التطبيق قيد التشغيل، بحسب سياسة التطبيق. افصل عدد النوافذ عن حياة العملية. / Last-window close and application termination depend on app policy and should be observed separately.

**رصد مرجعي / Reference fixture.** أغلق النافذة الأخيرة دون Quit؛ سجّل النوافذ واستمرار التطبيق وإمكانية فتح نافذة جديدة. / Close the last window without Quit and record process state and ability to open another window.

**الأدلة / Evidence:** `windows.last-close-policy`, `windows.commands`. [سجل الأدلة / Registry](../SOURCES.json).
