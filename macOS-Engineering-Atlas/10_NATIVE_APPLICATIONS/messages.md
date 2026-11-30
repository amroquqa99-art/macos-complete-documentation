# `app.messages` — Messages

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تطبيق المراسلة في macOS. هذا السجل يحمل التفصيل بدلاً من سطر الفهرس المختصر. / Apple's messaging client; this record supersedes the catalog's one-line entry. |
| 6–9 | appearance, geometry, materials, layers | قائمة محادثات ومنطقة رسائل؛ أعلى المحادثة أيقونة جهة اتصال أو مجموعة تفتح تفاصيلها. لا هندسة مقيسة هنا. / Conversation list and message area with a contact/group header control. Geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | ميزات Apple Intelligence على macOS 27 تعتمد على اللغة والمنطقة وقد تخضع لحدود استخدام. تلخيص المحادثات غير المقروءة يمكن إيقافه من Messages > Settings. / Summaries are scoped by language, region and usage limits and can be disabled in Settings. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Messages في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | إشعارات الرسائل تمرّ بإعدادات الإشعارات لكل تطبيق، وليست مسارًا خاصًا بالتطبيق. يظهر Echo في Notification Center مع إجراءات مثل الرد. / Notification delivery is governed by per-app notification settings, not by a Messages-specific channel. |
| 20–23 | edge cases, preferences, accessibility, variants | ترجمة المحادثة اختيار لكل محادثة؛ الردود الذكية والمقترحات عرضٌ لا يرسل تلقائيًا. عدم توفّر اللغة المدعومة يُبقي الميزة غير متاحة دون إثبات عطل. / Translation is per conversation; suggestions propose rather than send; unsupported language is an availability boundary, not a defect. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل حالة «مقروء/غير مقروء» عن حالة التلخيص والترجمة؛ لا تُرسل اقتراحًا دون اختيار المستخدم؛ اجعل إيقاف التلخيص فوريًا في الجلسة الحالية. / Separate read state from summary/translation toggles; suggestions require explicit choice; disabling takes effect in-session. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري: شغّل محادثة اصطناعية بين جهازين مصرح بهما؛ جرّب تلخيص محادثة غير مقروءة ثم أوقف الميزة من الإعدادات وسجّل أثره؛ فعّل الترجمة في محادثة واحدة وتحقق من عدم تأثيرها على الأخرى. / Use a synthetic conversation; toggle summarization and translation and confirm scope and reversibility. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لوجود الميزات ومسارات إعدادها. جودة التلخيص أو الترجمة ومواعيد التسليم غير مقيسة. / Feature availability and settings are sourced; quality and timing are unmeasured. |

**الأدلة / Evidence:** `app.feature.messages`, `app.feature.messages-summaries`, `app.feature.messages-translation`, `app.feature.messages-smart-reply`. [سجل الأدلة / Registry](../SOURCES.json).