# التقاطات يدوية لا تقدر السكربتات عليها / Manual captures

بعض القياسات تحتاج ملاحظة بشرية أو تسجيل موقوت لا تستطيعه سكربت قراءة فقط. كل حالة هنا مذكورة بشرطها ونتيجتها المتوقعة، وتُرفق ببصماتها. / Some measurements need timed human observation; every case below has a precondition and an expected outcome.

| ID | ما يُلاحَظ | الأدوات | ما لا يُفعل |
|---|---|---|---|
| `MFX-01` | تسلسل حركة فتح النوافذ والتصغير | تسجيل شاشة 60/120fps + `log stream` لـ`WindowServer` / `SkyLight` | لا يُستنتج زمن من اسم التأثير / no timing from an effect name |
| `MFX-02` | سلوك Dock عند التكبير والاختفاء | تسجيل شاشة مع تمرير مؤشر على مسار ثابت | لا يُقاس باختلاف نقطة البداية دون تسجيلها / start point must be recorded |
| `MFX-03` | Mission Control وSpaces وStage Manager | تسجيل شاشة + سرد `Spaces` بعد كل خطوة | لا يُفترض عدد المساحات / no assumed space count |
| `MFX-04` | VoiceOver مع تطبيق اختباري عربي | تسجيل صوتي + قائمة أوامر ملاحَظة | لا يُسجَّل محتوى شخصي / no personal content |
| `MFX-05` | ترتيب التركيز وFull Keyboard Access | قائمة عناصر مُقارَنة بين تمريرة وأخرى | لا يُعتمد على مرور واحد / a single pass is not a result |
| `MFX-06` | RTL والعربية في Finder وسطح المكتب | لقطات شاشة + قائمة اتجاه النص | لا تُقيَّم القراءة بالعين فقط دون علامة نصية / record a textual direction marker |
| `MFX-07` | Start-up chime وVolume feedback | تسجيل صوتي خارجي مع الإعدادين مفصولين | لا يُدمج التسجيل مع محتوى شخصي / keep recordings free of personal content |
| `MFX-08` | فصل الشاشة وعودتها (`WIN-20`) | لقطات إطار + `log stream` + إعادة توصيل عبر المنفذ نفسه | لا تُغيَّر الدقة أثناء الفصل / do not change resolution during the detach |

## كيف تُرفَق / How to attach

سمِّ كل ملف `<ID>-<state>.txt|json|png|mov`، وسجّل بصمة كل ملف، وسجّل ترتيب التشغيل بتوقيت رتيب (مثلًا `2026-11-30T10:04:11Z`). النتائج بلا ترتيب زمني تُرفض كدليل على السببية. / Name files with case ID and state, digest each file, and log the run order with monotonic timestamps; untimed results are rejected as causal evidence.