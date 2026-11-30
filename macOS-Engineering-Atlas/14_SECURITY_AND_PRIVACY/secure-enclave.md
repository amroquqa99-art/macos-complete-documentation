# `security.secure-enclave` — Secure Enclave

**السلوك الموثّق / Documented behavior.** نظام أمني معزول له جذر ثقة مستقل؛ استخدام Touch ID لا يكشف بيانات القياس الحيوي للتطبيق. / An isolated subsystem with a separate root of trust; the application does not receive biometric material through local authentication.

**رصد مرجعي / Reference fixture.** سجّل نوع العتاد ونتيجة عملية مصادقة فقط دون استنتاج الحالة الداخلية. / Record hardware and an authentication outcome without inferring internal state.

**الأدلة / Evidence:** `security.enclave`, `security.biometric-boundary`. [سجل الأدلة / Registry](../SOURCES.json).
