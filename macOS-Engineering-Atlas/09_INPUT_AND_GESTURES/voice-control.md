# `input.voice-control` — Voice Control

**السلوك الموثّق / Documented behavior.** Voice Control يوجه أوامر للتنقل والتحرير ويمكن إيقاف الاستماع؛ لا يعمل الإملاء القياسي في نفس الوضع. / Voice Control offers command and text modes; it takes over text dictation when enabled.

**رصد مرجعي / Reference fixture.** نفّذ أمر تمرير ثم أوقف الاستماع واختبر أن الأمر لا ينفّذ قبل الاستئناف. / Check ordinary command dispatch and paused behavior.

**الأدلة / Evidence:** `input.voice-mode`. [سجل الأدلة / Registry](../SOURCES.json).
