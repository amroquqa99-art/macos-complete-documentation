# `window.zoom` — Zoom

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | Zoom في AppKit تبديل بين إطار قياسي وإطار المستخدم، ويتوفر كخيار للنقر المزدوج لشريط العنوان. تاريخ التغييرات مؤجل. / AppKit Zoom toggles standard and user frames; it is a configurable title-bar double-click action. |
| 6–9: visuals | يتغير حجم الإطار وموضعه؛ قد يقترح التطبيق إطارًا قياسيًا أصغر من المساحة المتاحة. لا قياسات للظل أو السماحية. / Frame size and position can change; an app-provided standard frame need not fill the work area. |
| 10–14: states, transitions, I/O | يحسب AppKit الإطار القياسي ويعدله ليلائم الشاشة، ويقارن الإطار الحالي به، ثم يطلب الإطار الآخر. إذا لم يوجد إطار مستخدم محفوظ عند الحالة القياسية فقد لا يتغير الإطار؛ ويمكن للمفوّض الرفض. / Fit and compare the standard frame, choose the opposite state, and respect veto or missing saved user frame. |
| 15–16: motion, sound | مدة الانتقال ومنحناه والصوت `UNKNOWN`. / Transition timing, easing and sound unknown. |
| 17–19: dependencies, relations, APIs | `NSWindow.zoom`, `windowWillUseStandardFrame`, `windowShouldZoom`; لا تخلطه مع `window.fill` أو `ax.zoom`. / App-window framing and accessibility magnification are distinct. |
| 20–23: edges, preferences, AX, variants | إطار يلامس شاشتين، أو يطابق القياسي تقريبًا، أو نافذة يرفض مفوّضها. اختبر أمر القائمة أو إعداد شريط العنوان. / Test spanning displays, approximate frame match, delegate veto and non-pointer invocation where supported. |
| 24–25: implementation | في منصة بديلة، عرّف موفّر إطار قياسي منفصل عن maximize؛ لا تفترض أن التطبيقات الأجنبية تتيح عقد AppKit نفسه. / Separate the standard-frame provider from maximize; foreign clients may not offer the same contract. |
| 26–29: evidence, tests, acceptance, sources | `windows.zoom-standard-frame`, `windows.title-bar-actions`. fixture AppKit بإطار قياسي معلوم مختلف عن Fill وإطار مستخدم محفوظ؛ افحص التبديل والرفض. / Test a known standard frame distinct from Fill, round-trip to saved frame and verify veto. |
| 30–32: confidence, unknowns, limits | خوارزمية API موثقة؛ «بضعة بكسلات» ليست سماحية عددية مؤكدة. / Public algorithm is documented; “a few pixels” does not establish a numeric tolerance. |
