# `edge.close-vs-quit` — Close vs Quit

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | التفريق بين إنهاء نافذة وإنهاء تطبيق، بما فيها حالة آخر نافذة؛ تاريخ السلوك مؤجل. / Distinguish window close from application termination, including last-window behavior. |
| 6–9: visuals | النافذة قد تزول بينما يبقى مؤشر التطبيق في Dock إذا كان مفعّلًا. لا هندسة أو طبقات خاصة بهذه الحالة. / A window can disappear while the running-app indicator remains when enabled. |
| 10–14: states, transitions, I/O | `Command-W` يطلب إغلاق النافذة؛ `Command-Q` يطلب إنهاء التطبيق. بعد آخر نافذة، يمكن لمفوّض AppKit طلب الإنهاء ثم يراجع `applicationShouldTerminate` القرار. / Distinct requests; last-window policy may request termination, which remains subject to app confirmation. |
| 15–16: motion, sound | لا قياس لانتقال الإنهاء؛ راجع تنبيه رفض الإغلاق في [Lifecycle](../07_WINDOW_MANAGEMENT/lifecycle.md). / Termination motion unresolved; close-veto sound documented separately. |
| 17–19: dependencies, relations, APIs | `window.lifecycle`, `shell.dock`, `window.restoration`; `applicationShouldTerminateAfterLastWindowClosed`, `applicationShouldTerminate`. |
| 20–23: edges, preferences, AX, variants | افصل آخر نافذة عن `NSPanel` المتبقية؛ واختبر استعادة جلسة بعد Quit مع تشغيل خيار Close windows when quitting. لا تعتمد على رؤية مؤشر Dock من دون فحص إعداده. / Exercise last-window policy with an outstanding panel and quit/reopen under both restoration settings. |
| 24–25: implementation | واجهة الإغلاق لا تعطي صلاحية إجبار التطبيق على الإنهاء. اقرأ حالة التشغيل من مصدرها بدل استنتاجها من عداد النوافذ. / Track app lifetime directly; do not infer exit from zero windows. |
| 26–29: evidence, tests, acceptance, sources | `windows.commands`, `windows.last-close-policy`, `apple.windows.quit`. اختبر سياسة بقاء، وسياسة طلب إنهاء مع قبول ورفض. / Test stay-open, termination allowed, and a termination veto. |
| 30–32: confidence, unknowns, limits | دليل المستخدم يصف السلوك المعتاد وAppKit يوثق الاستثناء. لا تعمّم سياسة تطبيق واحد. / The user guide describes common behavior; AppKit documents the configurable exception. |
