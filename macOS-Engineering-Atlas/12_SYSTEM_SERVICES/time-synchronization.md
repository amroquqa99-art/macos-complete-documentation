# `service.time-synchronization` — Time Synchronization

**السلوك الموثّق / Documented behavior.** لا يوجد في هذه الجلسة مصدر يربط زمن النظام بمصدر تحديث بعينه. لا تستنتج NTP من الإعدادات. / No available source binds system time to a specific server.

**رصد مرجعي / Reference fixture.** سجّل إعدادات التاريخ/الوقت فقط عند توفر دليل. / Record only documented date/time settings when evidence is available.

**الأدلة / Evidence:** `shell.lock-unlock`, `fs.timemachine`. [سجل الأدلة / Registry](../SOURCES.json).
