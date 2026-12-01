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

## G27-11 — Search, launcher and actions (partial)

- `g27-11.action-arguments`: Selecting an action may expose required fields; Escape returns to search and Return runs the filled action.
- `g27-11.actions-filter`: Command-3 or the Shortcuts control narrows the search to actions.
- `g27-11.file-location`: Holding Command on a selected file exposes its location in the Finder workflow; exact presentation not measured.
- `g27-11.inline-tools`: The 27 guide documents inline arithmetic, unit/currency conversion and word definitions.

Independent Linux candidate: Separate text, scope, selected result, preview, action arguments and activation. Use cancellation tokens and generation IDs; asynchronous results may not steal focus. Treat quick-key text as a lookup, not shell code. Arithmetic uses restricted parser; currency data requires timestamp and availability.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.spotlight-browse-modes`: Spotlight exposes Applications, Files, Actions and Clipboard browse modes. Command-1..4 select them; Tab searches within an app; slash filters; Space opens Quick Look; Command reveals path; Return opens.
- `g27-21.spotlight-private-index`: Core Spotlight stores app-specific search indexes on device. Use named indexes; create a protected index for sensitive data and delete indexed items when their source content is removed.
- `g27-21.spotlight-activity-indexing`: NSUserActivity.isEligibleForSearch defaults false and can donate user-initiated activity to the on-device index. CSSearchQuery searches the app's indexes; neither API is a public way to draw or skin the system Spotlight panel.
- `g27-21.siri-ai-capability-gate`: Siri AI beta on macOS 27 requires an Apple Intelligence-capable Mac (M1 or later, or MacBook Neo A18 Pro), matching device/Siri language and an eligible Apple Account region. It adds personal-context understanding, onscreen awareness and app actions.
- `g27-21.siri-ai-language-matrix`: Apple Intelligence lists 15 supported languages; Siri AI beta starts with English, French, Japanese, Korean, Portuguese and Spanish. Arabic is absent from both published lists; keep Arabic UI localization separate from Siri AI capability.
- `g27-21.system-ui-integration-boundary`: Public APIs customize app integrations (Dock tile/menu, Control widgets, notification content/actions, Spotlight indexing), not the complete system Dock/Control Center/Notification Center/Spotlight UI. Exact shell geometry requires native reference captures.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
