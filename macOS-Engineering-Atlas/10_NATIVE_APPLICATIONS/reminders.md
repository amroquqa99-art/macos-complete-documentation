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
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري واحد: أنشئ تذكيرًا من وصف، راجع الاقتراحات، عدّل الوصف وتحقق من تعدّل التفاصيل؛ جرّب التصنيف التلقائي في قائمة اصطناعية، ثم احذف القائمة والتذكيرات في نهاية الحالة. / On one test account: create from description, inspect suggestions, edit the description and verify the details change; try auto-sectioning in a synthetic list, then delete the list and items at the end of the case.it and verify auto-sectioning in a synthetic list. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لإنشاء التذكير بالوصف واقتراحات الوقت والتكرار والتصنيف التلقائي في أقسام. جودة الاستخلاص وحالة المزامنة غير مقيستين. / `VERIFIED_OFFICIAL` for description-based creation, time and frequency suggestions, and automatic sectioning. Extraction quality and sync state are unmeasured. |

**الأدلة / Evidence:** `app.feature.reminders`, `app.feature.reminders-description`, `app.feature.reminders-organize`. [سجل الأدلة / Registry](../SOURCES.json).
