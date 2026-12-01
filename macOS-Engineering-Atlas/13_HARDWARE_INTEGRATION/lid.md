# `hw.lid` — Lid

**السلوك الموثّق / Documented behavior.** Apple توصي بإكمال الإيقاف قبل إغلاق الغطاء. وضع غطاء مغلق مع شاشة خارجية يحتاج شروط طراز منفصلة. / Do not close the lid before shutdown completes; external-display closed-lid behavior is separately scoped.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** قارن الحالات قبل وبعد الإغلاق في خمول عادي، ولا تفترض سياسة واحدة لكل شاشة وطاقة. / Observe lid changes and record output/power configuration.

**الأدلة / Evidence:** `hw.power-transitions`, `hw.sleep-policy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.lid`: Indexed Apple silicon laptop guidance. Supported Apple silicon laptops can start when their lid opens or external power is attached; this is hardware-dependent.
- `g27-12.lid-owner`: Indexed rolling upstream manual. A low-level inhibitor can transfer responsibility for lid/key handling from logind; do not create two competing handlers.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
