# `app.freeform` — Freeform

**السلوك الموثّق / Documented scope.** يقدم مساحة مرنة للأفكار والتعاون. / Offers a flexible collaborative canvas.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** أنشئ لوحة اختبار واختبر عملها محليًا قبل محاولة مشاركة منفصلة. / Check local canvas operations before attempting sharing.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.freeform`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ag — Operational contracts (partial)

- `freeform.l08ag-lock`: Locked items must be unlocked before movement, clipboard operations, resizing, rotation or alignment; the preceding audit also records grouping and stacking restrictions.
- `freeform.l08ag-permissions`: Board access and editing privileges can be configured, including individual changes and removal.
- `freeform.l08ag-stop-sharing`: When sharing stops, the owner retains the board and participants lose the shared listing, according to the preceding direct audit.
- `freeform.l08ag-collaboration26`: In the macOS 26 guide, editing a shared board depends on authorization from its owner.
- `freeform.l08ag-scenes15`: The macOS 15 review describes saved canvas views that can be navigated, reordered and printed or saved as PDF.
- `freeform.l08ag-canvas15`: The macOS 15 review reports optional grid snapping and panning by dragging while holding Space.
- `freeform.l08ag-folder-sharing`: The preceding audit records inherited access to later additions in a shared top-level folder; applicability to the reference build remains unverified.

Independent Linux design: Separate canvas geometry, saved scene viewport and object locks from authorization. Validate write permission and revocation epoch on the server, including offline replay. Snapshot exports explicitly. Folder permission inheritance is not a reference-build guarantee.

See [research and unexecuted reference fixtures](../25_TEST_SCENARIOS/l08ag-freeform-journal-research.md). Remaining gaps: object hierarchy, connectors, accessibility, collaboration recovery, export geometry and version pinning.
