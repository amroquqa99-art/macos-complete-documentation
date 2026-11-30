# `app.calendar` — Calendar

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تقويم Apple؛ يمكن إضافة حساباته من التطبيق أو من إعدادات Internet Accounts. / Apple's calendar app; accounts come from the app or Internet Accounts settings. |
| 6–9 | appearance, geometry, materials, layers | عروض اليوم والأسبوع والشهر؛ لا هندسة مقيسة هنا. / Day, Week and Month views; geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | في عروض Day/Week/Month يغيّر `Command-Plus` و`Command-Minus` حجم النص. إشعارات التقويم تخضع لإعدادات الإشعارات لكل تطبيق: يمكن إظهار شارة عدد الدعوات على أيقونة Dock، والسماح بالتنبيهات الحسّاسة للوقت. / Text size is adjustable by shortcut; notification behavior is per-app, including invitation badges and time-sensitive alerts. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Calendar في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | على macOS 27 يمكن إنشاء حدث بوصفه نصيًا فقط؛ تغيير الوصف يعدّل التفاصيل. يقترح Mail إجراءات من سياق الرسالة قد تُنشئ حدثًا في التقويم. / Events can be created from a description; Mail suggestions can create calendar events. |
| 20–23 | edge cases, preferences, accessibility, variants | ميزات Apple Intelligence غير متاحة بكل اللغات والمناطق وقد تخضع لحدود استخدام؛ التنبيهات الحسّاسة للوقت تتطلب إعدادًا إضافيًا داخل Focus. / Intelligence availability is scoped; time-sensitive alerts also need a Focus setting. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل هوية الحدث عن مصدر الحساب، وافصل حجم النص عن تكبير الشاشة. / Separate event identity from account, and text size from screen zoom. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري واحد: أنشئ حدثًا من وصف، عدّل الوصف وتحقق من تعدّل التفاصيل؛ بدّل حجم النص بـ`Command-+`/`-` وسجّل القيم ثم أعِد الحجم الابتدائي؛ عطّل تنبيه الحساب الاختباري ثم أعِده وتحقق من عودة السلوك. / On one test account: create an event from a description, edit it and verify the details change; change text size with `Command-+`/`-`, record the values, then restore the initial size; disable and re-enable the test account notifications and confirm the behaviour returns. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لأربعة مواضع موثّقة: إنشاء الأحداث بالوصف، تغيير حجم النص، شارة الدعوات، والتنبيهات الحسّاسة للوقت. جودة الاستخلاص وحالة المزامنة غير مقيستين. / `VERIFIED_OFFICIAL` for four documented items: description-based event creation, text-size change, invitation badges and time-sensitive alerts. Extraction quality and sync state are unmeasured. |

**الأدلة / Evidence:** `app.feature.calendar`, `app.feature.calendar-description`, `app.feature.calendar-text-size`, `app.feature.calendar-badge`. [سجل الأدلة / Registry](../SOURCES.json).
