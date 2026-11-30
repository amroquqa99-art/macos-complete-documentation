# `shell.cursor` — Cursor shapes and accessibility

**Contract / العقد.** `NSCursor` يوفّر مؤشرات دلالية كالسهم وI-beam واليد. Accessibility > Display يضبط الحجم ولون الإطار والملء، ويتيح تكبير المؤشر مؤقتًا عند استخدام Shake mouse pointer to locate. / Semantic cursors and system-wide appearance options are separate.

**Boundaries / الحدود.** عتبة اكتشاف الهزّ والهندسة والـhotspot غير مقاسة؛ لا تفترض أن كل مؤشر مخصص يستجيب بالطريقة نفسها. / Do not generalize shake detection, hotspot geometry or custom cursor behavior.

**Evidence and acceptance / الدليل والقبول.** `shell.cursor-appearance`. `SHELL-13`: قارِن السهم وI-beam، ثم بدّل إعداد حجم واحد في كل مرة وسجّل ما تغيّر. / Compare shape and appearance systematically.
