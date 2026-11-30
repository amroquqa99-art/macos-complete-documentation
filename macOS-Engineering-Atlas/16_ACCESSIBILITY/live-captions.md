# `ax.live-captions` — Live Captions

**السلوك الموثّق / Documented behavior.** ينسخ صوت التطبيقات أو الكلام المحيط على أجهزة Apple silicon مؤهلة؛ تنزيل اللغة الأولي مشروط بالاتصال. لا تفترض أهلية العربية. / Real-time captions are device/language/region scoped and require initial language data download.

**رصد مرجعي / Reference fixture.** استخدم كلامًا اصطناعيًا بإذن، واختبر عدم اكتشاف الصوت وتثبيت النافذة، وسجّل اللغة والتهيئة. / Use permitted synthetic speech; compare visibility with and without detectable audio.

**الأدلة / Evidence:** `ax.caption-scope`. [سجل الأدلة / Registry](../SOURCES.json).
