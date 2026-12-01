# `shell.spotlight` — Spotlight

| Fields | العربية / English |
|---|---|
| 1–4: identity, purpose, location | `shell.spotlight`؛ واجهة بحث النظام عن التطبيقات والملفات وغيرها. / System search surface for apps, files and other content. |
| 5: history | سجل فروق الإصدارات معلّق. / Historical deltas pending. |
| 6–9: visual, geometry, material, layering | حقل بحث ونتائج مرتبة؛ يمكن تحريك النافذة وتغيير حجمها. الأبعاد والمواد والطبقة فوق نوافذ Full Screen `UNKNOWN`. / Query field and ordered results; movable and resizable. Geometry, materials and fullscreen z-order are unknown. |
| 10–12: states, triggers, transitions | `closed` → `query` عبر `Command-Space`؛ كتابة الاستعلام تعرض نتائج؛ اختيار نتيجة ثم `Tab` يُظهر Quick Actions عندما تنطبق. التسميات نموذج وظيفي `INFERRED`. / The states are a functional model of the documented launch, query and result-action flow. |
| 13–14: input, output | `Return` يفتح المحدد؛ `Space` يعاين ملفاً مدعوماً؛ `Up Arrow` يستدعي بحثاً سابقاً وفق الدليل. فرّق بين بحث نصي ومعاينة وفتح وتنفيذ الإجراء (`spotlight.actions`). / Return opens, Space previews, Up Arrow recalls a search; distinguish query, preview, open and action. |
| 15–16: motion, sound | التأخير والانتقال والأصوات `UNKNOWN`. / Delay, transition and audio unknown. |
| 17–18: dependencies, relations | `fs.spotlight-indexing`, `fs.quick-look`, `app.finder`, `ecosystem.siri`. تكامل Siri AI Beta مشروط ولا يدخل في اختبار البحث الأساسي. / Siri AI Beta is conditional and out of the baseline search test. |
| 19: public APIs | لا يُفترض أن API الفهرسة يكشف ترتيب واجهة Spotlight. / An indexing API should not be treated as a UI ranking contract. |
| 20–23: edge cases, settings, access, variants | اختبر صفر نتائج أو ملفاً أزيل أو استعلاماً عربياً مع قارئ الشاشة. احتفاظ الموقع بعد السحب موثق، وإيماءة Dynamic Island موثقة لطراز PROLED XDR؛ الاحتفاظ بين إعادة التشغيل والشاشات غير مثبت (`spotlight.variants`). / Test no results, a removed file and an Arabic query with assistive tech. Dragged position persistence is documented, but reboot and cross-display scope are unverified. |
| 24–25: implementation | نموذج مرشح: استعلام ← موفّرات ← قائمة نتائج ← أفعال سياقية؛ تجاهل نتيجة استعلام قديم بعد كتابة جديدة. / Candidate pipeline: query → providers → results → contextual actions; ignore stale responses. |
| 26–29: evidence, tests, acceptance, sources | `apple.spotlight.guide`. اختبر `Command-Space` والكتابة والمعاينة ثم الفتح كإجراءات منفصلة؛ قارن نافذة مدفوعة إلى موقع آخر عند الفتح التالي. / Test invocation, typing, preview and open separately; compare placement on reopening after dragging. |
| 30–32: confidence, unknowns, limits | `VERIFIED_OFFICIAL` للاختصارات المذكورة؛ `UNKNOWN` للترتيب الداخلي وسياسات الفهرسة وRTL وتجربة دون اتصال. / Documented shortcuts are official; ranking internals, index policy, RTL and offline behavior remain unverified. |

## G27-01 — Golden Gate experience contracts

- `g27.excluded-apps`: In 27.2, a shared exclusion setting controls access by Siri, Search and suggestions; personal context and language availability have eligibility restrictions.
- `g27.siri-search`: Siri AI integrates with Spotlight search; the dedicated Siri application supports resuming synced conversations when eligible.

Independent implementation boundary: Cancel stale queries using generation IDs; honor per-provider access gates and exclusions before requesting personal context. Apple account-dependent behavior is not promised on Linux.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.
