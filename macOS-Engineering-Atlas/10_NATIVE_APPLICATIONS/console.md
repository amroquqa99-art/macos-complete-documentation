# `app.console` — Console

**السلوك الموثّق / Documented scope.** يعرض رسائل السجل للتشخيص. / Displays diagnostic log messages.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** ولّد رسالة معرّفة من تطبيق اختبار وحددها دون تصدير سجلات حساسة. / Find a synthetic log entry without exporting private logs.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.console`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ai — Operational contracts (partial)

- `console.l08ai-device-scope`: Selecting a device before querying scopes the log search to it; non-admin users may need administrator credentials.
- `console.l08ai-filters`: Queries can combine property-specific inclusion and exclusion filters, including process and message attributes.
- `console.l08ai-saved-search`: A completed log search can be saved for reuse.
- `console.l08ai-archive27`: The macOS 27 indexed guide describes opening a .logarchive from an expanded diagnostic report.

### Independent Linux translation

Keep device/archive identity, query predicates and authorization separate. Combine inclusion and exclusion predicates in a typed model; reject unrecognized fields rather than broadening the result. Treat logs and reports as potentially private, render text inertly, and gate export independently. No assertion about private Unified Logging indexing, retention or redaction algorithms.

[Reference fixtures](../25_TEST_SCENARIOS/l08ai-system-utilities.md). Remaining gaps: live stream pause/resume, severity, activity correlation, report types, sharing, privacy redaction, saved query grammar and accessibility. No empirical reference-build results.
