# `app.activity-monitor` — Activity Monitor

**السلوك الموثّق / Documented scope.** يعرض استخدام المعالج والذاكرة والطاقة والقرص والشبكة. / Shows CPU, memory, energy, disk and network activity.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** شغّل مهمة مؤقتة وقارن ظهورها قبل انتهائها وبعده. / Observe a temporary task before and after completion.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.activity-monitor`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ai — Operational contracts (partial)

- `activity-monitor.l08ai-process-views`: Process views include hierarchy, ownership, activity, selected rows and GPU grouping.
- `activity-monitor.l08ai-columns`: The user can choose visible columns; the guide gives five seconds as the default refresh interval.
- `activity-monitor.l08ai-pressure`: Memory pressure reflects multiple inputs, including free memory, swapping rate, wired memory and file cache; exact calculation is undisclosed.
- `activity-monitor.l08ai-memory-breakdown`: The memory pane distinguishes app, wired and compressed allocations, cached files and disk-backed swap.
- `activity-monitor.l08ai-energy`: Energy Impact is a relative consumption indicator; the 12-hour power column is laptop-specific and averages over the shorter available uptime when needed.
- `activity-monitor.l08ai-sleep`: App Nap, high-performance graphics requirements where supported, and preventing sleep are separate attributes.
- `activity-monitor.l08ai-quit`: Normal quitting may be refused to avoid data loss or disruption; forced termination is immediate and may cause data loss.
- `activity-monitor.l08ai-signal-auth`: A signal can be selected explicitly; acting on another owner's process may require administrator authentication.
- `activity-monitor.l08ai-linux-psi`: Linux PSI distinguishes some and full stall accounting; this is candidate input, not the Apple memory-pressure algorithm.

### Independent Linux translation

Use stable process identities including start time rather than PID alone. Compute rates from timestamped counters and represent missing samples explicitly. Linux PSI is not Apple's composite memory metric; label it separately and never invent energy conversion to watts. Normal exit, force termination and explicit signals must have independent authorization, target revalidation and confirmation paths.

[Reference fixtures](../25_TEST_SCENARIOS/l08ai-system-utilities.md). Remaining gaps: sampling precision, CPU normalization, disk/network/GPU counters, diagnostics, energy formula, accessibility and process races. No empirical reference-build results.

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.memory`: Indexed rolling Activity Monitor guide. Memory pressure depends on multiple indicators including free memory, swap rate, wired and file-cached memory.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.

## G27-23 — Activity Monitor coverage map

- `g27-23.activity-monitor-coverage`: the macOS 27 guide spans CPU, GPU, memory, energy, disk, network, cache, system diagnostics, process termination and refresh interval.
- Apple does not disclose the exact Energy Impact or memory-pressure formulas in this guide. Do not convert Energy Impact to watts or equate Linux PSI with Apple's composite memory metric.

[Full G27-23 native-app workflows and fixtures](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).
