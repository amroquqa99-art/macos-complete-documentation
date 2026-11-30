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
