# `app.time-machine` — Time Machine

**السلوك الموثّق / Documented scope.** ينسخ الملفات ويتيح استرجاع نسخ سابقة، ضمن شروط النسخة والمصدر. / Backs up files and allows retrieval of prior versions.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** أنشئ نسختين لملف اختبار وقارن بيانات النسخة المسترجعة. / Compare two versions of a disposable file.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.time-machine`. [سجل الأدلة / Registry](../SOURCES.json).

## L08aj — Operational contracts (partial)

- `time-machine.l08aj-setup`: Setup since Ventura 13 may offer disk erasure or adoption of a prior backup set; an encrypted backup requires a password for subsequent recovery.
- `time-machine.l08aj-retention`: Documented automatic retention uses hourly generations over one day, daily generations over one month and weekly generations thereafter, subject to deletion of older backups when capacity is exhausted.
- `time-machine.l08aj-incremental`: After the first copy, subsequent backups capture changed files; reconnecting a destination resumes the scheduled backup workflow.
- `time-machine.l08aj-menu-state`: The status menu exposes progress, last completed backup time and controls to initiate or stop a backup.
- `time-machine.l08aj-local-snapshot`: Local snapshots permit recovery even when the external backup device is absent; a snapshot of the last successful backup may be retained until its space is needed.
- `time-machine.l08aj-snapshot-gate27`: The macOS 27 guide limits local snapshots to APFS with automatic backup enabled; local snapshot dates are not the displayed external backup dates.
- `time-machine.l08aj-exclusion27`: The macOS 27 exclusion interface permits omission of selected items from backup.
- `time-machine.l08aj-disk-rotation27`: The macOS 27 guide describes rotation across destinations, independent change history for each disk and a common exclusion list.
- `time-machine.l08aj-timeline27`: The macOS 27 timeline can combine destinations or browse one selected backup disk.
- `time-machine.l08aj-restore-path`: The restore browser uses a selected Finder context and timeline, with recovered items returned to their original path.
- `time-machine.l08aj-timeline-validation`: The guide distinguishes the active timeline selection from a pulsing gray marker indicating loading or validation.
- `time-machine.l08aj-linux-restore`: restic 0.18.0 supports scoped snapshot restoration and preview; interrupted in-place restoration may leave incomplete files. This is not Time Machine format compatibility.

### Independent Linux translation

Keep repository identity, snapshot identity, source host, backup run state, coverage and last successful external completion separate. A local snapshot is not an independent failure-domain backup. Track each destination's cursor independently; do not advance it after a cancelled or failed run. Show unavailable versus loading versus validated generations separately. Stage restores under an explicitly authorized root; reject untrusted paths, symlink escape and implicit overwrite. A candidate Linux backend may use restic, but its restore format and retention are not Apple's. Preserve the last known recoverable copy until a newer verified one exists; this conservative policy is not a claim about Apple internals.

[Reference fixtures](../25_TEST_SCENARIOS/l08aj-backup-migration.md). Remaining gaps: network destinations and authentication, filesystem metadata, encryption implementation, local snapshot expiry, retention under pressure, error recovery, file conflicts, accessibility, animation and reference measurements. No empirical reference-build results.
