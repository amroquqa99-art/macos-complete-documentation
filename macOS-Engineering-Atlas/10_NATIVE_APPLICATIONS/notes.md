# `app.notes` — Notes

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | تطبيق ملاحظات Apple، يعمل محليًا ويتزامن عبر iCloud عند تفعيل المزامنة. / Apple's notes app with optional iCloud sync. |
| 6–9 | appearance, geometry, materials, layers | قائمة مجلدات وملاحظات، ومنطقة تحرير؛ لا هندسة مقيسة هنا. / Folder list, note list and an editing area; geometry unmeasured. |
| 10–14 | states, triggers, transitions, inputs, outputs | يمكن تلخيص صوت مسجَّل داخل Notes بـApple Intelligence (مثل محاضرة أو اجتماع). المزامنة اختيار: تفعيل «مزامنة هذا Mac» يخزّن الملاحظات في iCloud ويجعلها متاحة على أجهزة أخرى بنفس الحساب. / Recorded audio can be summarized; sync is opt-in via "Sync this Mac". |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Notes في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | أدوات الكتابة (Proofread/Rewrite/Summarize) متاحة في معظم مواضع الكتابة، بما فيها تطبيقات ومواقع الطرف الثالث، وليست خاصة بـNotes. / Writing Tools are system-wide rather than Notes-specific. |
| 20–23 | edge cases, preferences, accessibility, variants | ميزات Apple Intelligence غير متاحة بكل اللغات والمناطق وقد تخضع لحدود استخدام؛ لا يُستدل على أهليتها من إصدار النظام. / Intelligence availability depends on language, region and usage limits. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: افصل نص الملاحظة عن المرفقات والتسجيلات الصوتية، وافصل حالة المزامنة عن حالة الملاحظة. / Separate note content from attachments and audio, and sync state from note state. |
| 26–29 | evidence, verification, acceptance, sources | على `26B131` بحساب اختباري واحد: سجّل ملاحظة نصية اصطناعية بلا مرفقات، شغّل تسجيلًا صوتيًا قصيرًا بلا كلام شخصي، وجرّب التلخيص؛ ثم عطّل المزامنة وسجّل أثره وأعِد تفعيلها. اجعل التلخيص مشروطًا بأهلية Apple Intelligence؛ إن لم تتوفّر سجّل `UNKNOWN`. / On one test account: create a synthetic note, record a short silent audio clip and try summarisation; disable sync, record the effect, then re-enable it. Gate summarisation on Apple Intelligence eligibility; if unavailable, record `UNKNOWN`.ing; toggle summarization and sync separately. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` لوجود التلخيص وخيار المزامنة. جودة التلخيص وسلوك تعارض المزامنة غير مقيسين. / Feature presence is sourced; quality and sync-conflict behavior are unmeasured. |

**الأدلة / Evidence:** `app.feature.notes`, `app.feature.notes-audio-summary`, `app.feature.notes-sync`, `app.feature.writing-tools-scope`. [سجل الأدلة / Registry](../SOURCES.json).

## L08i — Organization, protection and collaboration boundaries (partial)

- `notes.l08i-filters`: Smart folders with multiple rules allow matching any rule or every rule.
- `notes.l08i-convert`: Conversion relocates its notes to the Notes folder and adds a tag derived from the old folder name.
- `notes.l08i-tag-rename`: Renaming updates references in notes and smart folders.
- `notes.l08i-tag-shared`: Converting a tag into ordinary text in a shared note changes it for all participants.
- `notes.l08i-share-copy`: Sending a copy creates a static document rather than ongoing collaboration.
- `notes.l08i-share-permissions`: Access scope and edit or view permission are separate choices; invited editors may be allowed to invite others.
- `notes.l08i-share-restrictions`: Locked notes and notes shared with the user cannot be shared again through this operation; smart folders and folders containing locked or incoming shared notes cannot be shared.
- `notes.l08i-lock-restrictions`: Quick Notes, shared notes, tagged notes and notes containing video, audio, PDF or document attachments are excluded from locking; unupgraded iCloud accounts are also excluded.
- `notes.l08i-lock-session`: Authentication unlocks locked notes within the account during use; explicit closure, inactivity or quitting closes them.
- `notes.l08i-password-reset`: Resetting a forgotten custom password establishes a password for future locks without changing the old credentials of existing locked notes.
- `notes.l08i-password-change`: Changing the known password updates locked notes; it is distinct from a reset.
- `notes.l08i-delete-local`: Local notes can be recovered through Recently Deleted for up to 30 days.
- `notes.l08i-delete-cloud`: Upgraded iCloud notes have a 30-day recovery window across devices; the Mac guide describes permanent iCloud deletion after 40 days.
- `notes.l08i-delete-other`: Notes in unupgraded iCloud or other provider accounts are described as permanently removed rather than moved to Recently Deleted.
- `notes.l08i-local-only`: On My Mac notes are local and not accessible on other Apple devices or iCloud.com.
- `notes.l08i-secure-scope`: Platform security documentation describes encrypted note attachments including images, sketches, tables, maps and websites, consistent with a restricted set of lockable content.

Independent Linux design: separate account capability, note identity, physical folder membership, saved query and tag identity. Implement rename and folder conversion transactionally; never conflate a static export with a shared object. Authorize changes at the service boundary, not merely in UI. Password resets must not imply decryption of existing notes; key lifecycle needs a separately reviewed security design. Lock eligibility and deletion policy models are proposals, not Apple algorithms. Never infer exact sync latency, inactivity timeout, conflict behavior or cryptographic details. See [reference fixtures](../25_TEST_SCENARIOS/notes-l08i.md).

Research 2026-11-30: queries site:support.apple.com/guide/notes smart folders tags any all convert, lock password reset attachments, share permissions, delete recover accounts. Read indexed Apple sections/excerpts, direct password guide lines 96–158; direct smart-folder and platform-security guides returned HTTP 429. Cross-checked iCloud web recovery and platform-security scope against Mac guide; all sources Apple, not independent behavioral confirmation. Exact build, sync conflicts, lock timing, security implementation, accessibility and note editor behavior remain open.
