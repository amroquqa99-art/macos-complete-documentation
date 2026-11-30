# `hw.lid` — Lid

**السلوك الموثّق / Documented behavior.** Apple توصي بإكمال الإيقاف قبل إغلاق الغطاء. وضع غطاء مغلق مع شاشة خارجية يحتاج شروط طراز منفصلة. / Do not close the lid before shutdown completes; external-display closed-lid behavior is separately scoped.

**رصد مرجعي / Reference fixture.** قارن الحالات قبل وبعد الإغلاق في خمول عادي، ولا تفترض سياسة واحدة لكل شاشة وطاقة. / Observe lid changes and record output/power configuration.

**الأدلة / Evidence:** `hw.power-transitions`, `hw.sleep-policy`. [سجل الأدلة / Registry](../SOURCES.json).
