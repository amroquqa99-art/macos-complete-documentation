# `security.keychain` — Keychain

**السلوك الموثّق / Documented behavior.** يختلف file-based keychain عن data protection keychain في سياق الاستخدام وسياسة الوصول؛ ليس كل عنصر متزامنًا. / File-based and data protection keychains differ in context and access policy; sync is a separate item property.

**رصد مرجعي / Reference fixture.** استخدم عنصرًا اصطناعيًا وسجّل سياق المستدعي ونتيجة الطلب دون قيمة العنصر. / Use a synthetic item and record context and status without the item value.

**الأدلة / Evidence:** `security.keychain-implementations`. [سجل الأدلة / Registry](../SOURCES.json).
