# `window.tiling` — Desktop Tiling

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | ترتيب نوافذ فوق سطح المكتب من الحواف أو عناصر Window؛ فرق الإصدارات غير مدروس. / Arrange windows on an ordinary desktop; historical differences pending. |
| 6–9: visuals | تظهر منطقة مميزة أثناء السحب. الهوامش قابلة للتفعيل. لون المعاينة وعتبتها وأبعادها `UNKNOWN`. / Highlighted preview region and configurable margins; preview color, threshold and dimensions unmeasured. |
| 10–14: states, transitions, I/O | اسحب ثم اترك عند ظهور المنطقة المرغوبة؛ يمكن استخدام Option أثناء السحب أو اختيار شطر/ربع من Window > Move & Resize. اختيار Fill & Arrange قد يعيد ترتيب أكثر من نافذة. / Drag and release into the highlighted target or select explicit layouts; arrangement commands can affect more than one window. |
| 15–16: motion, sound | وقت المعاينة والـ snap والتداخل مع إلغاء السحب أو الحركة الجارية غير مقاس. / Preview, snap, cancellation and sound unmeasured. |
| 17–19: dependencies, relations, APIs | `window.drag`, `window.fill`, `shell.mission-control`؛ دليل الواجهة لا يثبت API مدير النوافذ. / Layout, drag and Mission Control interact; no internal API established. |
| 20–23: edges, preferences, AX, variants | عبور الحافة العليا قد يفتح Mission Control؛ الوصول إلى شريط القوائم يمكن أن يطلب Fill. قارن المسارين مع الإعدادين، واختبر قائمة Window دون مؤشر. / Top-edge pass-through can invoke Mission Control, while menu-bar drag can Fill; test both as distinct paths. |
| 24–25: implementation | افصل حلّ منطقة الهدف والمعاينة عن الإسناد النهائي للإطار. أعطِ المضيف قرار التداخل مع إيماءات الحافة. / Separate hit-zone resolution and preview from commit; delegate edge conflicts to host policy. |
| 26–29: evidence, tests, acceptance, sources | `windows.tile-entry`, `apple.windows.tiling`. جرّب نصفًا وربعًا، وهوامش مفعّلة وموقوفة، ومسار خيار غير مدعوم. تحقّق أن التبليط هنا لا ينشئ Split View. / Check halves, quarters, margins and unsupported cases; verify no dedicated Split View Space for desktop tiling. |
| 30–32: confidence, unknowns, limits | أشكال الوصول موثقة؛ عتبات حدود الشاشة واختيار النوافذ الأخرى في Arrange `UNKNOWN`. / Entry points documented; edge thresholds and sibling-selection rules unverified. |
