# `hw.touch-id` — Touch ID

**السلوك الموثّق / Documented behavior.** بصمة مدعومة هي مسار تأكيد مشروط؛ بدء تشغيل Mac يتطلب كلمة مرور أولًا. / Eligible biometric use does not replace the first startup password login.

**رصد مرجعي / Reference fixture.** سجّل نوع المطالبة عند بدء التشغيل ثم فتح القفل لاحقًا؛ لا تسجّل أسرارًا. / Compare prompt types without recording credentials or biometric data.

**الأدلة / Evidence:** `hw.touch-id`, `shell.lock-unlock`. [سجل الأدلة / Registry](../SOURCES.json).
