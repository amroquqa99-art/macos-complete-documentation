# `hw.touch-id` — Touch ID

**السلوك الموثّق / Documented behavior.** بصمة مدعومة هي مسار تأكيد مشروط؛ بدء تشغيل Mac يتطلب كلمة مرور أولًا. / Eligible biometric use does not replace the first startup password login.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** سجّل نوع المطالبة عند بدء التشغيل ثم فتح القفل لاحقًا؛ لا تسجّل أسرارًا. / Compare prompt types without recording credentials or biometric data.

**الأدلة / Evidence:** `hw.touch-id`, `shell.lock-unlock`. [سجل الأدلة / Registry](../SOURCES.json).
