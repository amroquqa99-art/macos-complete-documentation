# `fs.trash` — Trash

**السلوك الموثّق / Documented behavior.** العناصر تبقى في Trash حتى الإفراغ؛ iCloud Drive تفرغ تلقائيًا بعد 30 يومًا؛ Put Back يعيد العنصر. / Local staging persists until emptied; iCloud empties after 30 days; Put Back restores.

**رصد مرجعي / Reference fixture.** نقل ملف إلى Trash، تحقّق من Put Back، ثم افرغه بعد تأكيد الحاجة. / Move a file to Trash, verify Put Back, then empty it only after confirming the need.

**الأدلة / Evidence:** `fs.trash`, `fs.findersettings`, `fs.storage`. [سجل الأدلة / Registry](../SOURCES.json).
