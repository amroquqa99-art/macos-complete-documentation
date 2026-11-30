# `hw.wake` — Wake

**السلوك الموثّق / Documented behavior.** لوحة المفاتيح والنقر قد يوقظان Mac، وطلب الشبكة مشروط. الاستيقاظ لا يعني فتح القفل. / Device activity or eligible network access can wake; wake is not unlock.

**رصد مرجعي / Reference fixture.** سجّل استيقاظ العرض ثم حالة المصادقة قبل عودة التطبيق. / Capture wake, authentication and return to the app separately.

**الأدلة / Evidence:** `hw.wake-input`, `shell.lock-unlock`. [سجل الأدلة / Registry](../SOURCES.json).
