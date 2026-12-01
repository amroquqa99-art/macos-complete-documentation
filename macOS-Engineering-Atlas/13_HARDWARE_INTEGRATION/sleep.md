# `hw.sleep` — Sleep

**السلوك الموثّق / Documented behavior.** إطفاء الشاشة وSleep وقفل الجلسة ليست حالة واحدة؛ مدد الشاشة تعتمد أيضًا على مصدر الطاقة. / Display-off, sleep and lock need separate observations and settings.

**رصد مرجعي / Reference fixture.** قارن طلب Sleep الصريح مع انتهاء مهلة الشاشة، واترك إعداد القفل ثابتًا في كل الحالات، وأعِد مهلة الشاشة إلى قيمتها الابتدائية. / Compare explicit sleep with a display-only idle timeout, holding the lock setting constant, and restore the display timer.

**الأدلة / Evidence:** `hw.sleep-policy`, `shell.saver-lifecycle`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.sleep`: Indexed macOS 27 guide; direct request HTTP 429. Sleep/wake guidance distinguishes waking from cold startup; eligible Touch ID or Apple Watch can replace password entry.
- `g27-12.kernel-sleep`: Indexed rolling upstream kernel documentation. Supported system sleep states are kernel and platform dependent; suspend-to-RAM and suspend-to-idle must not be equated.
- `g27-12.login1`: Indexed upstream version 256 manual; not installed-host evidence. PrepareForSleep signals bracket sleep transitions; delay inhibitors allow bounded preparation.
- `g27-12.inhibit`: Indexed upstream systemd guidance. Listening for preparation signals without a delay inhibitor is racy; delay ownership and deadlines matter.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
