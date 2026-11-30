# `fs.pkg` — PKG

**السلوك الموثّق / Documented behavior.** المثبّت (`pkg`) نظام حزم macOS؛ مسار التنفيذ والصلاحيات يختلفان عن DMG. / Installers have distinct execution and permission paths.

**رصد مرجعي / Reference fixture.** سجّل مطالبة الصلاحيات عند التثبيت دون تثبيت حقيقي على جهاز إنتاج. / Record the permission prompt without installing on a production machine.

**الأدلة / Evidence:** `fs.bundle`, `fs.storage`. [سجل الأدلة / Registry](../SOURCES.json).
