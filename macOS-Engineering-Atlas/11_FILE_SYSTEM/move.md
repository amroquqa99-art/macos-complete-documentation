# `fs.move` — Move

**السلوك الموثّق / Documented behavior.** النقل يغيّر الموقع وليس المحتوى؛ عبر الأقراص قد يتحول إلى نسخة وحذف. / Moves change location, not content; cross-volume may copy-then-delete.

**رصد مرجعي / Reference fixture.** قارن النقل داخل القرص وبين قرصين بنفس الملف وسجّل المسار والحالة. / Compare same-volume and cross-volume moves and record path and state.

**الأدلة / Evidence:** `fs.filemanager`, `fs.hierarchy`. [سجل الأدلة / Registry](../SOURCES.json).
