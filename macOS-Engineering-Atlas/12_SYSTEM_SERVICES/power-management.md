# `service.power-management` — Power Management

**السلوك الموثّق / Documented behavior.** خيارات الخمول والطاقة تؤثر في بدء الحفظ والقفل. لا تُنسب سياسة thermal إلى هذا المستند. / Idle and power settings affect saver/lock policies; no thermal claims.

**رصد مرجعي / Reference fixture.** ثبّت مهلة اختبارية وقارن بدء الحفظ مع/بدون قفل. / Set a test idle timeout and compare saver start with and without lock.

**الأدلة / Evidence:** `shell.saver-lifecycle`, `ax.zoom-options`, `shell.lock-unlock`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.runtime-pm`: Indexed rolling upstream kernel documentation. Device runtime power state and system-wide sleep state are distinct.
- `g27-12.upower`: Indexed upstream CLI manual. UPower exposes battery and device information with enumeration and monitoring commands.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
