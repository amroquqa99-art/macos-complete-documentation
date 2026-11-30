# `app.photos` — Photos

**السلوك الموثّق / Documented scope.** يستورد الصور والفيديو وينظمها. / Imports and organizes photos and videos.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** استورد صورتين اصطناعيتين وافصل الملف الأصلي من عرض المكتبة. / Compare original files with imported library entries.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.photos`. [سجل الأدلة / Registry](../SOURCES.json).

## L08u — Library identity, storage, albums and export (partial)

- `photos.l08u-managed`: Import settings distinguish files copied into the library from files referenced at their original locations; externally stored files require separate backup and are not automatically uploaded.
- `photos.l08u-consolidate`: Selected referenced files can be copied into the managed library using Consolidate.
- `photos.l08u-location`: The default System Photo Library resides in Pictures and can be moved to other local or external storage.
- `photos.l08u-additional`: Other libraries accept imported files but do not automatically display iCloud Photos content merely by being opened.
- `photos.l08u-system-designation`: The current library can be designated as the System Photo Library through settings, enabling iCloud Photos use.
- `photos.l08u-optimize`: Download Originals retains full-resolution local copies; Optimize Mac Storage can retain smaller local representations and store originals in iCloud.
- `photos.l08u-live-optimize`: With optimized storage and low available disk space, a Live Photo may have only a still image locally; opening it normally plays the complete asset.
- `photos.l08u-album-remove`: Deleting an item from an ordinary album removes album membership rather than the library item.
- `photos.l08u-smart-delete`: Deleting items from a Smart Album deletes the library items, unlike removing ordinary album membership.
- `photos.l08u-recovery`: Library deletion moves items to Recently Deleted for 30 days, during which they are absent from other library views and can be restored.
- `photos.l08u-duplicates`: Merging selected duplicates retains one library asset and puts discarded duplicates in Recently Deleted; selection and metadata merge algorithms are unmeasured.
- `photos.l08u-smart-predicates`: Smart Albums are dynamic queries with one or more category/operator/value predicates and any/all combination.
- `photos.l08u-smart-sync`: Mac-created Smart Albums do not appear in Photos on iPhone or iPad.
- `photos.l08u-original-export`: Unmodified original export can emit assigned IPTC metadata and keywords in a separate XMP sidecar; a Live Photo is exported as still image and video files.
- `photos.l08u-upload-status`: Referenced files are counted as Items on This Mac Only; a referenced-photo Smart Album can identify candidates for consolidation.
- `photos.l08u-privacy-lock`: Hidden and Recently Deleted albums can require Touch ID or a password.
- `photos.l08u-gps`: A preference controls inclusion of embedded location information when sharing or exporting photos.

Independent Linux proposal: model managed asset identity separately from source path, album membership, dynamic query and cloud availability. Require verified copy and durable metadata transaction before switching a referenced asset to managed storage. Distinguish removing membership from trashing an asset; show the destructive scope before a Smart Album deletion. Keep recoverable trash and avoid deleting files merely because duplicate detection suggests a match. Export Live Photo pairs and optional XMP without overwriting originals. Do not claim Apple's database schema, merge algorithm or encryption from these guides. See [fixtures](../25_TEST_SCENARIOS/photos-l08u.md).

Research 2026-11-30: searched Apple Photos System Photo Library, referenced files and consolidation, duplicates, deletion, Smart Albums, unmodified originals XMP and Live Photos. Directly read 27 Photos settings lines 149–190. Four direct requests returned 429 (27 referenced-files guide, library overview, export and import support article); limited indexed evidence used; no import claim beyond available evidence. All behavioral sources first-party Apple. No Mac runtime, independent reviewer or real storage implementation. Unknown: exact library schema, asset/metadata merge rules, offline originals, recovery cutoff clock, sync races, export collision behavior, accessibility and visual details.
