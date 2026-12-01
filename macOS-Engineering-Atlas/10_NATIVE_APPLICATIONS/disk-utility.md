# `app.disk-utility` — Disk Utility

**السلوك الموثّق / Documented scope.** يدير الأقراص وصور الأقراص ومجموعات RAID. / Manages disks, images and RAID sets.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** اعرض بيانات صورة قرص اختبار دون الكتابة على وسيط إنتاج. / Inspect a test image without writing to a production disk.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.disk-utility`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ai — Operational contracts (partial)

- `disk-utility.l08ai-hierarchy`: Full view exposes devices and their subordinate storage objects; volume-only view is the initial default and offers a narrower operation set.
- `disk-utility.l08ai-allocation`: APFS allocates capacity on demand; optional reserve guarantees availability and quota limits allocation.
- `disk-utility.l08ai-delete`: Deleting a volume removes it from its container and destroys its contents.
- `disk-utility.l08ai-repair-order`: Apple directs repair from the bottom of the displayed hierarchy toward the device, including volume groups and containers.
- `disk-utility.l08ai-recovery`: A current backup is recommended, and startup-disk repair is performed from macOS Recovery.
- `disk-utility.l08ai-shortcuts27`: The macOS 27 guide lists Command-1 for volume-only and Command-2 for all devices; shortcuts may depend on keyboard layout.
- `disk-utility.l08ai-linux-udisks`: udisksd provides D-Bus interfaces to inspect and manipulate storage devices; this is a Linux backend candidate, not APFS equivalence.

### Independent Linux translation

Separate physical device, partition, container, group and volume identities; render a projection rather than treating a filtered view as the data model. UDisks is a candidate integration boundary; do not expose APFS-specific reserve/quota controls on filesystems without equivalent semantics. Before any destructive action, revalidate stable target identity and generation, require explicit authorization and recovery plan. No automatic erase on repair failure.

[Reference fixtures](../25_TEST_SCENARIOS/l08ai-system-utilities.md). Remaining gaps: erase versus delete, restore, images, RAID, mount/eject, encrypted volumes, repair failures, hardware health and accessibility. No empirical reference-build results.
