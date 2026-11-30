# `edge.display-disconnect` — Display Disconnect

**السلوك الموثّق / Documented behavior.** تغيّر إعدادات العرض حدث معلن؛ توزيع النوافذ بعد إزالة شاشة يحتاج رصدًا على تهيئة محددة. / Display changes are observable; post-disconnect window placement is configuration-dependent and needs measurement.

**رصد مرجعي / Reference fixture.** سجّل تخطيطًا معروفًا قبل وبعد فصل شاشة غير رئيسية ثم وصلها وقارن مواضع النوافذ. / Capture topology and window frames before detach, after detach and after reattach.

**الأدلة / Evidence:** `windows.display-work-area`, `hw.displays`. [سجل الأدلة / Registry](../SOURCES.json).
