# `ax.internationalization` — Internationalization

**السلوك الموثّق / Documented behavior.** استخدم واجهات قابلة للترجمة وموارد منفصلة وصيغًا محلية. تجنّب تركيب الجمل من أجزاء لا تراعي ترتيب اللغة. / Use localizable APIs and resources rather than concatenating language-dependent segments.

**رصد مرجعي / Reference fixture.** بدّل اللغة والمنطقة وافحص ترتيب العناصر والعناوين الطويلة والبيانات المختلطة. / Test locale changes, long strings and mixed-script content independently.

**الأدلة / Evidence:** `ax.localization-tools`, `ax.rtl-guidance`. [سجل الأدلة / Registry](../SOURCES.json).
