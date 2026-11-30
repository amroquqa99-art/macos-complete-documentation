# `ecosystem.universal-clipboard` — Universal Clipboard

**السلوك الموثّق / Documented behavior.** تميّز الحافظة المشتركة بين انتقال نص أو وسائط والنسخ الكامل للملفات. لا تفترض زمن صلاحية ثابتًا. / Shared clipboard and local pasteboard are distinct, and whole-file transfer has separate requirements.

**رصد مرجعي / Reference fixture.** انسخ نصًا اصطناعيًا، اختبر لصقه محليًا ثم بعيدًا وسجّل الحالات. / Compare local and peer paste with synthetic input.

**الأدلة / Evidence:** `ecosystem.clipboard`, `input.pasteboard-api`. [سجل الأدلة / Registry](../SOURCES.json).
