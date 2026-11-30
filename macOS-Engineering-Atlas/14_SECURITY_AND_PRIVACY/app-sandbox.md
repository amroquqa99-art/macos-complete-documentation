# `security.app-sandbox` — App Sandbox

**السلوك الموثّق / Documented behavior.** تحصر النواة وصول التطبيق المعزول؛ يعبّر entitlement عن القدرة المطلوبة وقد يظل إذن المستخدم لازمًا. / Kernel-enforced sandboxing limits access; an entitlement may still require consent.

**رصد مرجعي / Reference fixture.** افحص عمود Sandbox في Activity Monitor لتطبيق اختباري معلوم البناء؛ سجّل الإذن منفصلًا. / Use Activity Monitor to inspect a known test app and record resource permission separately.

**الأدلة / Evidence:** `security.sandbox-entitlements`. [سجل الأدلة / Registry](../SOURCES.json).
