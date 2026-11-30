# `sound.accessibility-audio` — Accessibility Audio

**السلوك الموثّق / Documented behavior.** كتم مؤثرات VoiceOver لا يكتم نطقه؛ ducking يخفض صوت محتوى آخر أثناء النطق، والتموضع يتطلب Stereo. / VoiceOver effects mute excludes speech; ducking lowers other audio and positional cues require stereo.

**رصد مرجعي / Reference fixture.** اختبر تشغيل النطق مع مصدر ثابت قبل وبعد ducking ثم اختبر كتم المؤثرات منفصلًا. / Compare speech, effects and unrelated playback under independent toggles.

**الأدلة / Evidence:** `sound.voiceover`, `sound.settings`. [سجل الأدلة / Registry](../SOURCES.json).
