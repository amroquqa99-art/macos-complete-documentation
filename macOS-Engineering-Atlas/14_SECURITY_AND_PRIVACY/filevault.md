# `security.filevault` — FileVault

**السلوك الموثّق / Documented behavior.** تشفير التخزين الداخلي على Apple silicon موجود حتى عند إيقاف FileVault؛ تشغيله يضيف حماية بيانات اعتماد المستخدم إلى إتاحة مفتاح وحدة التخزين. / Internal storage is encrypted even with FileVault off on Apple silicon; enabling FileVault adds a user credential requirement to key protection.

**رصد مرجعي / Reference fixture.** على جهاز اختباري مُهيّأ مسبقًا افصل حالة إعداد FileVault عن مطالبة فتح القرص، دون تصوير كلمة المرور أو مفتاح الاسترداد. / On a preconfigured lab Mac, distinguish setting state from the unlock prompt without recording secrets.

**الأدلة / Evidence:** `security.volume-encryption`. [سجل الأدلة / Registry](../SOURCES.json).
