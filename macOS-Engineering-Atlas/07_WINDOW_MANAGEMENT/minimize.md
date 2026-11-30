# `window.minimize` — Minimize

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | تصغير النافذة من زر أصفر أو `Command-M`؛ تطور التأثيرات التاريخي مؤجل. / Use the yellow button or Command-M. Historical changes to effects are pending. |
| 6–9: visuals | الوجهة منطقة في Dock أو أيقونة التطبيق وفق الإعداد؛ قياسات المستطيل والطبقات `UNKNOWN`. / The Dock area or app icon is the destination; destination geometry and layers are unmeasured. |
| 10–14: states, transitions, I/O | نافذة ظاهرة → طلب تصغير → تمثيل في Dock. افحص الاستعادة على نفس معرّف النافذة، ولا تفترض نتيجة كل نقرة على أيقونة تطبيق متعدد النوافذ. / Track window identity through minimize and restore; clicking a multi-window app icon needs a separate fixture. |
| 15–16: motion, sound | اختيار تأثير التصغير موثق. المسار والمدة والإلغاء والصوت `UNKNOWN`. / The setting selects an effect; trajectory, timing, cancellation and audio are unknown. |
| 17–19: dependencies, relations, APIs | `shell.dock`, `app.system-settings`, `motion.minimize`; دليل `performClose` يشير إلى `NSWindow.performMiniaturize`. / Dock and window lifecycle are separate participants; AppKit names `performMiniaturize`. |
| 20–23: edges, preferences, AX, variants | جرّب نافذة واحدة ونوافذ متعددة، الوجهتين، وتغيير الشاشة أثناء الحركة. افحص استعادة الهدف عبر لوحة المفاتيح ومع Reduce Motion. / Test both destinations and multi-window apps, display changes, keyboard restore and Reduce Motion. |
| 24–25: implementation | اعزل طلب التصغير عن تأثيره المرئي. اربط الوجهة بالنافذة أو التطبيق بحسب الإعداد. / Separate the state request from the animation and select destination by preference. |
| 26–29: evidence, tests, acceptance, sources | `windows.commands`, `dock.presentation`, `apple.appkit.perform-close`. اختبر أن التصغير لا ينهي التطبيق، وأن اختيار الوجهة يغيّر تمثيل Dock دون فقدان المستند. / Verify both representations and retained window/document state. |
| 30–32: confidence, unknowns, limits | الأوامر والخيارات موثقة؛ ترتيب التركيز والاستعادة أثناء الرسوم غير مرصود. / Commands and options are documented; focus and interrupted restore were not observed. |
