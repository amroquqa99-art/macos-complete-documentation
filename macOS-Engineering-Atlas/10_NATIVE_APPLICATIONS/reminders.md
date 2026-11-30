# `app.reminders` — Reminders

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تطبيق تذكيرات Apple، يعمل محليًا ويتزامن عبر iCloud عند تفعيل المزامنة. / Apple's reminders app with optional iCloud sync. |
| 6–9 | appearance, geometry, materials, layers | قوائم وتذكيرات داخل القائمة؛ لا هندسة مقيسة هنا. / Lists and items; geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | يمكن إنشاء تذكير بوصفه نصيًا؛ تظهر اقتراحات للتاريخ والوقت والتكرار في تفاصيل التذكير. يمكن اقتراح تذكيرات وتصنيف التذكيرات المرتبطة تلقائيًا في أقسام داخل القائمة. / A reminder can be created from a description with suggested date/time/frequency; suggestions and automatic sectioning are separate behaviors. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Reminders في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | يقترح Mail إجراءات قد تُنشئ تذكيرًا من رسالة؛ والقائمة نفسها تظهر كأداة في Notification Center. / Mail suggestions can create reminders; the list also appears as a Notification Center widget. |
| 20–23 | edge cases, preferences, accessibility, variants | ميزات Apple Intelligence غير متاحة بكل اللغات والمناطق وقد تخضع لحدود استخدام. / Intelligence availability is scoped by language, region and usage limits. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل القائمة عن القسم، والتذكير المقترح عن التذكير المقبول. / Separate list from section, and a suggested item from an accepted one. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري: أنشئ تذكيرًا من وصف، راجع الاقتراحات، ثم عدّل الوصف وتحقق من تعدّل التفاصيل؛ جرّب التصنيف التلقائي في قائمة اصطناعية. / Create from description, inspect suggestions, then edit and verify auto-sectioning in a synthetic list. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لإنشاء التذكير بالوصف والتصنيف التلقائي. جودة الاستخلاص وحالة المزامنة غير مقيستين. / Documented features are sourced; extraction quality and sync state are unmeasured. |

**الأدلة / Evidence:** `app.feature.reminders`, `app.reminders-description`, `app.reminders-organize`. [سجل الأدلة / Registry](../SOURCES.json).