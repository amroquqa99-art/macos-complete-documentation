# `sound.startup-chime` — Startup Chime

**السلوك الموثّق / Documented behavior.** المحفّز إقلاع أو إعادة تشغيل على جهاز داعم، ويمكن تبديل Play sound on startup. لا تستنتج مسار عينات الصوت من إعدادات إخراج الجلسة. / Startup/restart may produce a chime; the Sound setting can disable it. Session audio routing is not proven for pre-login sound.

**رصد مرجعي / Reference fixture.** سجّل مقارنة تشغيل وإيقاف بصوت خارجي مضبوط، ومهلة القفل والبدء دون افتراض زمن ثابت. / Capture on/off recordings across equivalent starts; log hardware and distinguish cold boot from restart.

**الأدلة / Evidence:** `sound.chime`, `sound.settings`. [سجل الأدلة / Registry](../SOURCES.json).
