# `app.mail` — Mail

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تطبيق بريد Apple، يتعامل مع حسابات البريد عبر الإعدادات وواجهة التطبيق. / Apple's mail client; accounts live in Internet Accounts settings and in the app. |
| 6–9 | appearance, geometry, materials, layers | قائمة صناديق بريدية، ولوحة رسائل، ولوحة قراءة؛ وعلى macOS 27 تظهر «Priority Messages» في صندوق الوارد. الهندسة غير مقيسة هنا. / Mailbox list, message list and reading pane; macOS 27 surfaces Priority Messages. Geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | يمكن إضافة حساب من داخل التطبيق (Mail → Add Account) ليظهر في Internet Accounts؛ وحساب iCloud المُعد في إعدادات Apple Account يظهر هناك أيضًا. تعطيل ميزة الحساب أو حذفه قد يحذف بيانات مخزّنة في التطبيقات. / Accounts can be added from the app; disabling or deleting an account may remove app-stored data. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Mail في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | يقترح التطبيق إجراءات سريعة من سياق المحادثة، مثل إنشاء حدث في التقويم أو تذكير. يتكامل مع Markup للتعليق على المرفقات، ومع Hide My Email لتوليد عنوان بديل في حقل «From». / Suggestions can create calendar events or reminders; Markup and Hide My Email are separate integrations. |
| 20–23 | edge cases, preferences, accessibility, variants | إضافة حساب من مزوّد غير مُدرج تمرّ عبر «Add Other Account» وتحتاج بيانات المزوّد. ميزات Apple Intelligence غير متاحة بكل اللغات والمناطق وقد تخضع لحدود استخدام؛ لا يُستدلّ على أهليتها من إصدار النظام وحده. / Provider-specific flows are documented and the label reads "Add Other Account"; Apple Intelligence availability depends on language and region and may have usage limits. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل هوية الحساب عن هوية الصندوق والرسالة؛ لا تخلط ترتيب نتائج البحث بترتيب الاستلام؛ اجعل الاقتراحات عرضًا لا يعدّل الحالة قبل موافقة صريحة. / Separate account, mailbox and message identity; rankings are not receive order; suggestions are proposals until accepted. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري واحد: أضف حسابًا من داخل التطبيق، ثم عطّل ميزةً واحدة وسجّل ما يظهر، وأعِد تفعيلها وتحقق من عودة السلوك؛ قارن البحث بكلمة معروفة في صندوق صغير؛ أنشئ تذكيرًا من رسالة اصطناعية ثم ألغِ الاقتراح. مقارنة بنيّتين مختلفتين خارج نطاق مضيف مرجعي واحد. / On one test account: add the account, disable one feature, record the effect, re-enable it and confirm the behaviour returns; compare search on a small mailbox; create a reminder from a synthetic message and cancel it. Comparing two different OS builds is out of scope for a single reference host. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لسلوك الحسابات والاقتراحات والتلخيص كما وثّقته Apple. لا تُنسب نتائج بحث أو ترتيب أو جودة تلخيص إلى بناء محدد قبل قياسه. / Account, suggestion and summary behavior are sourced; search ranking and summary quality are unmeasured. |

**الأدلة / Evidence:** `app.feature.mail`, `app.feature.mail-accounts`, `app.feature.mail-suggestions`, `app.feature.mail-priority`, `app.feature.mail-markup`, `app.feature.mail-search`. [سجل الأدلة / Registry](../SOURCES.json).

## L08p — Message projections, rule ordering and send/privacy boundaries (partial)

- `mail.l08p-smart-query`: Smart Mailboxes select messages across storage mailboxes using any/all predicates and optional Sent/Trash inclusion; deleting the query preserves underlying messages.
- `mail.l08p-category`: Sender recategorization applies to current and future messages; time-sensitive messages in non-primary categories also appear in Primary, subject to regional availability.
- `mail.l08p-rule-order`: Enabled rules are evaluated in list order, which can be changed; disabling preserves the rule.
- `mail.l08p-rule-sync`: Rules synchronize through configured iCloud Drive, but associated scripts and sound files do not.
- `mail.l08p-rule-conditions`: Rules support multiple predicates with any/all matching and multiple configured actions.
- `mail.l08p-search-filters`: Search tokens combine conjunctively; users can search headers, date ranges and message attributes, or use uppercase Boolean operators.
- `mail.l08p-search-ranking`: Top Results ranking considers recent reading and replies, VIPs and contacts among other factors.
- `mail.l08p-send-later`: Scheduled messages appear in the Send Later mailbox.
- `mail.l08p-undo-delay`: The undo-send interval is configurable or can be disabled.
- `mail.l08p-privacy-fetch`: Privacy protection masks IP and privately fetches remote content in the background on receipt rather than on viewing.
- `mail.l08p-privacy-block`: With protection off, remote-content blocking and IP hiding can be configured separately; junk messages never display remote content. Network tracking settings can affect IP hiding.
- `mail.l08p-outbox`: If configured, unavailable SMTP causes messages to remain in Outbox for subsequent retry.
- `mail.l08p-smtp-accept`: A successful final DATA response transfers delivery responsibility to the receiving SMTP server, not proof of recipient receipt.

Independent Linux design: model Smart Mailboxes as read-only queries over identities; distinguish category projections from physical moves. Evaluate ordered rules with explicit action permissions and prevent imported rules from automatically executing scripts or sending mail. Implement a durable outgoing queue with cancellable pre-submission state, uncertain submission state (e.g. lost final reply), and accepted state. Never advertise SMTP acceptance as delivery or cancellation after submission as recall. Default to blocking remote content absent explicit consent; Apple-style private prefetch needs independently validated infrastructure and threat model. See [fixtures](../25_TEST_SCENARIOS/mail-l08p.md).

Research 2026-11-30: queries site:support.apple.com/guide/mail send later undo send, rules smart mailboxes, search privacy, RFC 5321 DATA acceptance. Direct smart-mailbox guide lines 91–147 and search lines 69–146 inspected; direct send, Rules (regional copy) and privacy requests returned HTTP 429, indexed excerpts/table used. Protocol indexed text corroborates independent delivery contract only. No reference Mac, independent reviewer, or actual mail transport. Unknown: offline scheduled-send timing, undo race, rules stop behavior, attachments, search indexing, account sync, privacy proxy internals and accessibility.
