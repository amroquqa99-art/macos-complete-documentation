# `app.messages` — Messages

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تطبيق المراسلة في macOS. هذا السجل يحمل التفصيل بدلاً من سطر الفهرس المختصر. / Apple's messaging client; this record supersedes the catalog's one-line entry. |
| 6–9 | appearance, geometry, materials, layers | قائمة محادثات ومنطقة رسائل؛ أعلى المحادثة أيقونة جهة اتصال أو مجموعة تفتح تفاصيلها. لا هندسة مقيسة هنا. / Conversation list and message area with a contact/group header control. Geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | ميزات Apple Intelligence على macOS 27 تعتمد على اللغة والمنطقة وقد تخضع لحدود استخدام. تلخيص المحادثات غير المقروءة يمكن إيقافه من Messages > Settings. / Summaries are scoped by language, region and usage limits and can be disabled in Settings. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Messages في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | تسليم الإشعارات يخضع لإعدادات الإشعارات لكل تطبيق، لا لمسار خاص بـMessages؛ فاصل التسليم عن المحتوى. / Notification delivery is governed by per-app notification settings, not a Messages-specific channel; keep delivery separate from content. |
| 20–23 | edge cases, preferences, accessibility, variants | ترجمة المحادثة اختيار لكل محادثة؛ الردود الذكية والمقترحات عرضٌ لا يرسل تلقائيًا. عدم توفّر اللغة المدعومة يُبقي الميزة غير متاحة دون إثبات عطل. / Translation is per conversation; suggestions propose rather than send; unsupported language is an availability boundary, not a defect. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل حالة «مقروء/غير مقروء» عن حالة التلخيص والترجمة؛ لا تُرسل اقتراحًا دون اختيار المستخدم؛ اجعل إيقاف التلخيص فوريًا في الجلسة الحالية. / Separate read state from summary/translation toggles; suggestions require explicit choice; disabling takes effect in-session. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري واحد: شغّل محادثة اصطناعية داخل الجلسة نفسها؛ جرّب تلخيص محادثة غير مقروءة، أوقف الميزة من الإعدادات، ثم أعِد تفعيلها وتحقق من عودة السلوك؛ فعّل الترجمة في محادثة واحدة وتحقق من عدم تأثيرها على الأخرى. تجربة «جهازان موقّعان» خارج نطاق مضيف مرجعي واحد. / On one test account: summarise a synthetic conversation in this session, disable the feature, re-enable it and confirm the behaviour returns; enable translation in one conversation and verify the others are unaffected. A two-signed-in-device case is out of scope for a single reference host. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لوجود الميزات ومسارات إعدادها. جودة التلخيص أو الترجمة ومواعيد التسليم غير مقيسة. / Feature availability and settings are sourced; quality and timing are unmeasured. |

**الأدلة / Evidence:** `app.feature.messages`, `app.feature.messages-summaries`, `app.feature.messages-translation`, `app.feature.messages-smart-reply`. [سجل الأدلة / Registry](../SOURCES.json).

## L08aa — Message lifecycle, transport capabilities and recovery (partial)

- `messages.l08aa-unsend-window`: iMessage retraction is offered for up to two minutes after sending.
- `messages.l08aa-edit-window`: A sent iMessage permits at most five edits in the first fifteen minutes; the transcript exposes prior versions to both parties.
- `messages.l08aa-legacy`: Recipients using older supported-family software may retain the original after retraction and receive edit updates as separate messages; the newer feature requires macOS 13, iOS 16, iPadOS 16.1 or visionOS 1 onward.
- `messages.l08aa-transport`: SMS, MMS and RCS do not support this editing/retraction operation; a mixed group with an iMessage recipient may receive an update.
- `messages.l08aa-schedule`: Send Later permits a schedule up to fourteen days ahead; deletion before scheduled delivery cancels the pending message.
- `messages.l08aa-local-delete`: Ordinary removal affects the user's transcript rather than the recipient's; iCloud Messages propagates deletion among the user's enabled devices.
- `messages.l08aa-recover`: Recently Deleted recovery is available up to thirty days; the guide describes removal across the user's devices after thirty days and permanent iCloud deletion after forty days. Undo Send deletions are not recoverable.
- `messages.l08aa-retention`: A finite Keep Messages interval automatically removes old conversations and attachments.
- `messages.l08aa-audio-expiry`: Unsaved audio messages expire two minutes after playback and cannot be recovered.
- `messages.l08aa-attachment-selection`: Conversation details allow selecting and deleting multiple attachments within a content category.
- `messages.l08aa-forwarding`: Mac SMS/MMS/RCS forwarding requires iMessage on both iPhone and Mac with the same Apple Account.
- `messages.l08aa-pin`: Dragging or the context menu pins and unpins conversations at the top of the sidebar.
- `messages.l08aa-unread`: Users can jump to the earliest unread message, mark conversations read or unread including bulk selection, and filter to unread conversations.
- `messages.l08aa-historic-ventura`: An independent 2022 Ventura review corroborates the introduction of iMessage edit and unsend and their lack of support for standard SMS.

Independent Linux design: distinguish queued, dispatched, edited, retracted and locally trashed messages. Gate mutations by negotiated transport capability and authenticated message ownership. Preserve revision identity, expose remote compatibility limitations and never report local deletion as recipient erasure. Use a server-authoritative clock and atomic edit-count checks; exact deadline inclusivity and race behavior are unmeasured, so the candidate model refuses actions at the boundary. Schedule cancellation needs an acknowledged state transition; a local UI deletion alone cannot promise remote cancellation. No Apple protocol emulation or proprietary service access is implied. See [fixtures](../25_TEST_SCENARIOS/messages-l08aa.md).

Research 2026-11-30: queries Apple Mac Messages undo edit limits, schedule fourteen days, forwarding SMS MMS RCS, delete retention and pin/unread; Ars Technica Ventura review. Directly inspected macOS 27 deletion guide lines 40–122 and rolling organization guide lines 64–136. Direct schedule, IE edit and PH setup URLs returned HTTP 429; indexed evidence only for those topics. iPhone scheduling guide consulted for comparison, not treated as Mac evidence. The historical review corroborates edit/unsend and SMS restriction only. Unknown: exact clock cutoff inclusivity, server race arbitration, schedule encryption/transport and offline behavior on Mac, group delivery updates, cloud retention edge cases, accessibility and animation. No Mac runtime or independent reviewer.
