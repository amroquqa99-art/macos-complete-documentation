# `service.launchd` — launchd

**السلوك الموثّق / Documented behavior.** الدليل لا يصف daemon داخليًا؛ الواجهة الموثقة هي Login Items وApp Background Activity. لا يستنتج منها سلوك تشغيل الخدمات. / The documented surface is login items and background activity; it does not describe the daemon.

**رصد مرجعي / Reference fixture.** أوقف شغّل عنصر دخول اختباري وسجّل الواجهة دون تغيير النظام. / Toggle a test login-item surface and record the UI, leaving system state unchanged.

**الأدلة / Evidence:** `service.login-items`, `service.bg-activity`. [سجل الأدلة / Registry](../SOURCES.json).
