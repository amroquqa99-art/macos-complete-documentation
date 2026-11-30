# `security.authentication-dialogs` — Authentication Dialogs

**السلوك الموثّق / Documented behavior.** سياسة LocalAuthentication تميز النجاح والإلغاء وطريقة بديلة؛ ينبغي ألا يُنفّذ التطبيق إجراءً معتمدًا إذا أُلغي الطلب. / The policy supports success, cancellation and alternative methods; a protected action should not proceed after cancellation.

**رصد مرجعي / Reference fixture.** شغّل إجراءً اصطناعيًا قابلًا للإلغاء وسجّل النتيجة فقط. / Exercise a cancellable synthetic action and collect outcome only.

**الأدلة / Evidence:** `security.auth-policy`, `hw.touch-id`. [سجل الأدلة / Registry](../SOURCES.json).
