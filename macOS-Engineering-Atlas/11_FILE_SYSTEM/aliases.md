# `fs.aliases` — Aliases

**السلوك الموثّق / Documented behavior.** سحب تطبيق خارج Applications ينشئ aliasًا؛ ش مدير الملفات يميّز المسار المنطقي عن الفيزيائي. / App drag creates an alias; logical and physical paths differ.

**رصد مرجعي / Reference fixture.** قارن فتح alias بعد نقل الأصل، وسجّل أي خطأ متوقع عند فقده. / Open an alias after moving the original and record the expected failure state.

**الأدلة / Evidence:** `fs.hierarchy`, `fs.filemanager`. [سجل الأدلة / Registry](../SOURCES.json).
