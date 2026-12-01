# `app.journal` — Journal

**السلوك الموثّق / Documented scope.** يسجل ملاحظات عن الأحداث والتجارب. / Captures entries for everyday moments and experiences.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** اكتب قيدًا تجريبيًا وأغلق التطبيق ثم راجع الاستمرار دون بيانات شخصية. / Create and reopen a synthetic entry.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.journal`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ag — Operational contracts (partial)

- `journal.l08ag-journals26`: The macOS 26 review describes separate journals, multimedia entries and iCloud synchronization.
- `journal.l08ag-export`: The rolling guide describes printing one or multiple entries, selecting a date range and exporting PDF.
- `journal.l08ag-toolbar26`: The macOS 26 reviewer reports a difference in toolbar translucency between browsing and editing; no opacity or timing measurement is established.

Independent Linux design: Separate journal/entry identity, civil entry dates, timestamps and attachments. Authorize exports and scope selection to the selected journal; PDF is an independent disclosure boundary. No Apple merge algorithm, encryption or lock behavior is inferred.

See [research and unexecuted reference fixtures](../25_TEST_SCENARIOS/l08ag-freeform-journal-research.md). Remaining gaps: authentication, search, deletion, backup, conflicts, export fidelity and measured toolbar states.
