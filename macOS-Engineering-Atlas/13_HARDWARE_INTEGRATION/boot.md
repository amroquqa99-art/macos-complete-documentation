# `hw.boot` — Boot

**السلوك الموثّق / Documented behavior.** في Apple silicon يُظهر الضغط المطوّل عند الإقلاع Startup Options. صوت الإقلاع اختياري؛ لا يثبت جاهزية جلسة المستخدم. / Apple silicon Startup Options and the optional chime are distinct observable stages.

**رصد مرجعي / Reference fixture.** سجّل بدء تشغيل عادي وظهور Options في تجربة منفصلة دون تغيير قرص الإقلاع. / Record ordinary startup and startup-options entry independently without changing the disk.

**الأدلة / Evidence:** `hw.startup-options`, `sound.chime`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.plymouth`: Indexed upstream project overview. Plymouth supports boot-time splash themes; firmware-owned screens are not covered by that claim.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
