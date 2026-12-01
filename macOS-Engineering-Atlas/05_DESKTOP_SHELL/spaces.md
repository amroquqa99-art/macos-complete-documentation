# `shell.spaces` — Spaces

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | أسطح عمل ينشئها المستخدم من Mission Control؛ الفروق التاريخية مؤجلة. / Desktops created through Mission Control; historical deltas pending. |
| 6–9: visuals | مصغّرات في Spaces bar، بما فيها Full Screen وSplit View؛ القياسات والطبقات غير موثقة. / Thumbnails include Full Screen and Split View; geometry and layers unmeasured. |
| 10–14: states, transitions, I/O | أنشئ، فعّل، انقل نافذة ثم احذف؛ إذا احتوى Desktop Space المحذوف على نوافذ تنتقل إلى Space أخرى. التنقل بـ Control-Left/Right أو الإيماءة وفق وسيلة الإدخال. / Create, activate, move windows, then delete; windows in a deleted desktop are rehomed. |
| 15–16: motion, sound | انتقال الإيماءة والعودة قبل الاجتياز وزمن السحب عند الحافة والصوت غير مقاسة. / Gesture transition, reversal, edge dwell and sound unmeasured. |
| 17–19: dependencies, relations, APIs | `shell.mission-control`, `shell.dock`, `window.full-screen`, `window.split-view`, `shell.stage-manager`; لا بروتوكول مدير المساحات مفترض. / Shell features consume the Space context; no internal API assumed. |
| 20–23: edges, preferences, AX, variants | `Assign To` في Dock: All Desktops أو This Desktop أو Desktop on Display أو None بحسب التهيئة. خيار التطبيق ذي النوافذ المفتوحة قد ينقل المستخدم إلى Space أخرى. قارن تبديلًا بلوحة المفاتيح وشاشتين. / App assignment and activation routing are configurable; test separate displays and keyboard-only navigation. |
| 24–25: implementation | افصل سياسة إحالة التطبيق عن عضوية كل نافذة، واحتفظ بمعرّف Space مستقر عند إعادة ترتيبها. / Separate app assignment from window membership and keep stable IDs across reorder. |
| 26–29: evidence, tests, acceptance, sources | `windows.spaces-routing`, `apple.spaces.guide`. أنشئ A وB، انقل نافذة إلى B، احذف B؛ تأكد من بقائها في Space موجودة، دون افتراض وجهة معينة. / Test rehoming after deletion without assuming which survivor receives the window. |
| 30–32: confidence, unknowns, limits | المدخلات والعضوية موثقة؛ سياسة اختيار Space البديلة والأولوية عند فصل الشاشة غير مثبتة. / Routing is documented; survivor selection and output removal are unverified. |

## G27-03 — Current experience contracts (partial)

- `g27-03.app-routing`: App assignment and automatic switching to a space containing app windows are separately configurable.

Independent Linux candidate: Use stable workspace IDs and independent window membership, app assignment and activation-routing policies. Treat workspace removal as an atomic rehome operation; no window should disappear. Re-resolve target identity at gesture commit, and cancel if the target was removed.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.
