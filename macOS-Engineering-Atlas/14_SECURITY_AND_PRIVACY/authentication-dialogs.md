# `security.authentication-dialogs` — Authentication Dialogs

**السلوك الموثّق / Documented behavior.** على macOS تدعم سياسة `deviceOwnerAuthentication` المصادقة بـTouch ID أو Apple Watch أو كلمة مرور المستخدم، وتوفّر الحوار زرّ إلغاء وزرّ بديل؛ عند الإلغاء يعيد التقييم الخطأ `userCancel`. / On macOS `deviceOwnerAuthentication` supports Touch ID, Apple Watch or the user's password; the dialog exposes cancel and fallback buttons, and cancellation returns `userCancel`.

**توصية تنفيذية / Implementation requirement.** عند الإلغاء أو الخطأ لا يُنفَّذ الإجراء المحمي؛ يعامل التطبيق نتيجة التقييم كمصدر قرار وحيد. / A cancelled or failed evaluation must not perform the protected action.

**رصد مرجعي / Reference fixture.** شغّل إجراءً اصطناعيًا قابلًا للإلغاء وسجّل النتيجة فقط. / Exercise a cancellable synthetic action and collect outcome only.

**الأدلة / Evidence:** `security.auth-policy`, `hw.touch-id`. [سجل الأدلة / Registry](../SOURCES.json).