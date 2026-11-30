# `window.fill` — Fill

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | Fill يوسّع نافذة سطح المكتب؛ متاح من Window أو Fill & Arrange في السياقات المدعومة. لا مقارنة تاريخية. / Fill expands a desktop window; entry points include Window and Fill & Arrange. History pending. |
| 6–9: visuals | يمتد الإطار ضمن المساحة التي يسمح بها شريط القوائم وDock. لا قيمة ثابتة لهوامش الإطار أو ظله. / Frame extends within the available desktop area; exact margins and shadow are unmeasured. |
| 10–14: states, transitions, I/O | إطار سابق → Fill → إطار أوسع في سطح المكتب. يمكن ضبط النقر المزدوج لشريط العنوان على Fill؛ دليل Apple يوثق الرجوع للحجم السابق عبر Option-click في سياق التكبير. / Title-bar double-click can select Fill; Apple documents returning to the previous size using Option-click in the maximize workflow. |
| 15–16: motion, sound | قيّم زمن أول إطار وآخر إطار؛ لا نتائج حركة أو صوت مسجلة. / Timing and audio have no recorded measurements. |
| 17–19: dependencies, relations, APIs | `shell.dock`, `shell.menu-bar`, `window.zoom`, `window.full-screen`. لا عقد API خاص بـ Fill مثبت هنا. / Dock and menu bar affect working bounds; no macOS Fill API established here. |
| 20–23: edges, preferences, AX, variants | Dock جانبي أو مخفي، نافذة ذات حد أقصى للحجم، شاشات متعددة، وتشغيل الأمر من القائمة بدل الإشارة. / Test side/hidden Dock, size-constrained windows, multiple displays and menu invocation. |
| 24–25: implementation | احفظ الإطار السابق واستعمل مساحة عمل الشاشة من المضيف لكل إخراج. / Store the previous frame and resolve work area per output. |
| 26–29: evidence, tests, acceptance, sources | `windows.fill-work-area`, `windows.title-bar-actions`, `apple.windows.tiling`. قارن حدود النافذة قبل وبعد Fill وتحقق من عدم إنشاء Space بملء الشاشة. / Compare frames and confirm no new full-screen Space. |
| 30–32: confidence, unknowns, limits | هدف Fill موثق؛ سلوك الإخفاء التلقائي وحدود الأحجام الدقيقة غير مقاسة. / Work-area intent documented; auto-hide interaction and exact bounds unmeasured. |
