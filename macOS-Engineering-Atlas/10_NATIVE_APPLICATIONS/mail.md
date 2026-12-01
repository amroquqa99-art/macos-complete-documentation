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

## L08q — Attachments, threads, follow-up and migration (partial)

- `mail.l08q-preview`: Space or force click previews an attachment; inline images and single-page PDFs can be toggled between icon and inline presentation.
- `mail.l08q-remove`: Removing attachments preserves a marked message but deletes the attachments on the IMAP server; independently saved files are retained.
- `mail.l08q-download`: The save directory is configurable and automatic downloading follows account settings.
- `mail.l08q-drop-account`: Mail Drop requires an Apple Account; iCloud sending may use it automatically, while another provider prompts unless configured otherwise.
- `mail.l08q-drop-storage`: Cloud-hosted attachments are encrypted, retained up to thirty days, and excluded from ordinary iCloud storage usage.
- `mail.l08q-drop-limits`: The service supports attachments up to 5 GB, a 1 TB Mail Drop storage limit, and a thirty-day download window.
- `mail.l08q-conversation`: Conversation grouping is on by default, can be disabled, and supports expanded threads, keyboard traversal and configurable chronological display order.
- `mail.l08q-archive-scope`: Archiving a conversation affects its messages in the current mailbox, not related messages in other mailboxes.
- `mail.l08q-follow-up`: Follow-up suggestions resurface sent messages after three days without response; suggestions can be dismissed or disabled.
- `mail.l08q-vip`: Inbox messages from VIP senders appear in a VIP Smart Mailbox, including messages within conversations.
- `mail.l08q-junk-server`: Server-side spam filtering may move mail even with local junk filtering disabled.
- `mail.l08q-junk-order`: An option runs local junk evaluation before user-created rules; resetting removes learned junk criteria.
- `mail.l08q-junk-exempt`: Exemptions can include Contacts, previous correspondents and messages addressing the user's full name.
- `mail.l08q-blocked`: Blocked messages can be marked in the inbox rather than automatically removed; a banner links to the blocked settings.
- `mail.l08q-import`: Mail accepts exported Apple Mail mailboxes or mbox files and places imported messages in a new Import mailbox.
- `mail.l08q-export`: Exports use mbox packages and create a new name instead of overwriting an existing export.
- `mail.l08q-eml`: A single raw message can be saved as EML; dragging a conversation to the desktop saves separate EML files.
- `mail.l08q-thread-headers`: Message-ID identifies messages; In-Reply-To identifies parent messages and References may identify conversation threads.

Independent Linux proposal: separate message storage identity, thread membership and current mailbox selection. Preview untrusted attachments in an isolated renderer; require explicit confirmation and a verified saved copy before destructive server attachment removal. Cloud transfer requires consent and explicit expiry/limit disclosure. Treat follow-up as a local suggestion, not automatic sending; do not infer Apple's thread or spam classifier. Stage mbox import in a separate destination, retain originals and avoid overwriting exports. RFC 5322 is interchange guidance, not evidence of Apple's threading implementation. See [fixtures](../25_TEST_SCENARIOS/mail-l08q.md).

Research 2026-11-30: web searches site:support.apple.com/guide/mail conversation follow up VIP, attachments Mail Drop removal mailbox export, junk blocked settings; Mail Drop limits; RFC 5322 thread headers. Read indexed sections of all cited guides; direct follow-up guide returned HTTP 429. No independent behavioral review; RFC supports protocol identity only. Unknown: actual thread algorithm, follow-up exclusions, spam accuracy, MIME preservation on import, cloud link revocation, server mutation rollback and accessibility. No Mac runtime.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-badges`: Application Dock tile badgeLabel is a short custom string. Window tile default badge derives from the app Dock icon; custom content view suppresses the app badge and leaves the label overlaid.
- `g27-21.notification-permission`: Request notification authorization in context, before scheduling notifications. The first request prompts; later calls do not. Users can change authorization at any time in System Settings; query current settings before choosing behavior.
- `g27-21.notification-grouping-summaries`: threadIdentifier groups related notifications; categoryIdentifier selects actions; relevanceScore helps choose summary feature; summaryArgument adds context. Apple Intelligence can summarize long/stacked notifications and Reduce Interruptions Focus prioritizes likely-urgent items.
- `g27-21.spotlight-private-index`: Core Spotlight stores app-specific search indexes on device. Use named indexes; create a protected index for sensitive data and delete indexed items when their source content is removed.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.

## G27-23 — Mail Priority Messages, summaries and categories

- `g27-23.mail-priority-messages`: View > Show Priority Messages presents time-sensitive messages. It depends on Apple Intelligence and does not replace VIPs, rules, unread filters or user-defined urgency.
- `g27-23.mail-summary-smart-reply`: AI message/thread summaries and Smart Reply remain suggestions. Preserve the source thread and require explicit user verification of recipient, facts and tone before sending.
- `g27-23.mail-categories`: the current guide describes Primary, Transactions, Updates and Promotions. Category assignment must not hide or destructively move the underlying message.
- `g27-23.apple-intelligence-eligibility`: availability is feature-specific by hardware, language and region; ordinary mail remains usable when AI features are unavailable.

[Full G27-23 native-app workflows and exact image references](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts and fixtures](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).
