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

## L08k — Scheduling, nested tasks and Calendar integration (partial)

- `reminders.l08k-due`: Date-only reminders leave time disabled; an optional advance notification precedes the due date.
- `reminders.l08k-urgent`: Urgent alarms are delivered on the iPhone or iPad designated as the user's Find My location device, with iCloud reminders synchronization required.
- `reminders.l08k-recurrence`: Custom repeat intervals include hourly, daily, weekly, monthly and yearly; monthly and yearly patterns include ordinal weekday rules.
- `reminders.l08k-repeat-end`: A repeating schedule can be given an end date.
- `reminders.l08k-snooze`: Reappearing notification for an unfinished item is distinct from a repeating schedule.
- `reminders.l08k-all-day`: Preferences set the notification time for all-day tasks and optionally show them as overdue beginning the following day.
- `reminders.l08k-location`: Arrival or departure alerts require Location Services; the location radius is adjustable and paired-car arrival/departure options are documented.
- `reminders.l08k-first-trigger`: For the documented time-plus-arrival combination, the first trigger produces the alert; subsequent delivery semantics are unmeasured.
- `reminders.l08k-subtask-create`: Indenting or dragging onto a parent creates a subtask; outdent removes the nesting. Creation in Smart Lists is not supported.
- `reminders.l08k-subtask-cascade`: Completion, deletion and movement of a parent also affect its subtasks.
- `reminders.l08k-smart-convert`: Conversion transfers items to the default list with a tag derived from the new smart list name; nested items become top-level entries. Shared and default lists are ineligible.
- `reminders.l08k-smart-tags`: Tag-based smart lists support included/excluded tags and all-versus-any matching.
- `reminders.l08k-smart-compat`: Some filters introduced in macOS 13 cannot be displayed on macOS 12 or earlier and corresponding older mobile systems.
- `reminders.l08k-assignment`: Shared iCloud list participants can be assigned tasks, reassigned or cleared. Assignment to another participant generates a notification which can be muted.
- `reminders.l08k-calendar`: Calendar can display, create, edit and complete scheduled reminders, as introduced with Sequoia.
- `reminders.l08k-calendar-repeat`: Future instances are dimmed and cannot be completed until the current instance is completed.
- `reminders.l08k-calendar-review`: Independent Sequoia review corroborates scheduled reminders in Calendar and direct completion and creation.

Independent Linux design: separate date-only values from zoned timestamps, recurring occurrence identity from notification delivery, and physical task ownership from saved list predicates. Model a task hierarchy with explicit cascade transactions and preview destructive conversion to a smart list. Never grant notification delivery or location access without explicit permission. Only allow completion of the active occurrence; the actual Apple recurrence-generation algorithm, DST and missed occurrence policies remain unknown. See [reference fixtures](../25_TEST_SCENARIOS/reminders-l08k.md).

Research 2026-11-30: queries site:support.apple.com/guide/reminders dates locations repeat urgent, smart lists tags subtasks, shared assignment; site:support.apple.com/guide/calendar scheduled reminders; macOS Sequoia Calendar reminders Ars Technica review. Direct dates and smart-list guides read, indexed subtasks/assignment and versioned 26 details used; Calendar direct returned 429, rolling and 27 indexed sections agree. Apple 2024 announcement and independent September 2024 review corroborate historical integration. No reference runtime. Unknown: exact build, permission-denial UX, DST, offline recurrence, notification delivery race, task cascade rollback, grocery classification, templates, and accessibility.
