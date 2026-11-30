# `edge.weak-connectivity` — Weak Connectivity

**السلوك الموثّق / Documented behavior.** إشعار مسار الشبكة واتصال Wi-Fi لا يثبتان وصول طلب إلى الخادم. / Path change and Wi-Fi association do not prove request completion.

**رصد مرجعي / Reference fixture.** على شبكة اختبار قارن طلبًا ناجحًا بطلب يتأخر رغم اتصال الجهاز؛ سجّل حالة المسار والطلب مستقلين. / Compare successful and delayed requests on a controlled network and log path and request status separately.

**الأدلة / Evidence:** `edge.path-events`, `service.wifi`. [سجل الأدلة / Registry](../SOURCES.json).
