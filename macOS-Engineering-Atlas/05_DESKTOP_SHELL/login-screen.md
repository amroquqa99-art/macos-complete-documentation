# `shell.login-screen` — Login window

**Contract / العقد.** `Login window shows` يختار قائمة المستخدمين أو حقلي الاسم وكلمة المرور. خيارات الإتاحة المهيأة لنافذة الدخول تنطبق على جميع المستخدمين هناك؛ الإتاحة داخل الجلسة تُضبط منفصلة. / Login can list users or prompt for name/password; login accessibility settings and per-session settings are distinct.

**Boundaries / الحدود.** هذا سجل نافذة تسجيل الدخول العادية، وليس واجهة فكّ تشفير الإقلاع. لا تعرض نسخة Linux حقولًا أو خيارات غير مؤكدة من مدير الجلسة. / This concerns post-boot login UI, not preboot unlocking; the actual display manager owns authentication.

**Evidence and acceptance / الدليل والقبول.** `shell.login-presentation`. `SHELL-16`: في جهاز اختبار، قارن نمطي العرض وتوفر VoiceOver أو Zoom حيث يدعمه السياق، وسجّل موضع التركيز دون التقاط أسماء أو أسرار. / Verify the two presentation modes and scoped accessibility settings using synthetic account data.

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.auto-login`: Indexed rolling Apple support article. Automatic login during startup does not imply automatic unlock after sleep, logout or switching users.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
