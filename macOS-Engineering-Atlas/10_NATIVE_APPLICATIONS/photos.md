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

## L08v — Non-destructive editing and motion assets (partial)

- `photos.l08v-original`: Photos retains the unedited original when adjustments are made; duplication creates a separate editable version.
- `photos.l08v-compare`: Holding M or the comparison control displays the unedited image temporarily; release restores the edited view.
- `photos.l08v-copy-edits`: Adjustments can be copied to one or multiple selected items.
- `photos.l08v-live-duplicate`: Duplicating Live Photos offers a choice of the combined motion asset or a still-only copy.
- `photos.l08v-live-scope`: Live Photo adjustments normally affect both image and motion, except retouching, red-eye correction and markup affect only the still.
- `photos.l08v-live-controls`: Trim handles, audio toggle, key-frame selection and loop, bounce, long-exposure or still-only modes are provided.
- `photos.l08v-live-revert`: Revert to Original can restore an edited Live Photo.
- `photos.l08v-selective`: Up to six color selections have hue, saturation, luminance and similarity-range controls, with eyedropper selection.
- `photos.l08v-levels`: Levels offers five tonal handles from black to white, with RGB, luminance and channel-specific automatic correction.
- `photos.l08v-curves`: Curves permits overall and individual RGB adjustments and sampling image points to define black, middle or white references.
- `photos.l08v-filters`: Filters expose adjustable intensity; changes save automatically unless undone or reverted.
- `photos.l08v-styles`: For images captured on iPhone 16 or later, tone and color share a two-dimensional control, intensity has its own slider, and reset is available.
- `photos.l08v-reset-slider`: Double-clicking an adjustment slider resets that individual adjustment.
- `photos.l08v-darktable-history`: darktable 5.6 offers selective history-stack paste with append or overwrite modes; this is a candidate implementation comparison, not Apple behavior.

Independent Linux proposal: preserve immutable source bytes and versioned edit recipes; comparison is transient UI state. Distinguish still-only operations from operations affecting both members of a motion asset. A candidate preview path must not write originals, and a revert must restore the source recipe without deleting other versions. Record color space, transfer function, alpha and pixel format in rendering fixtures. No interpolation, filter matrices or Apple color-processing math can be inferred from the controls alone. darktable is a comparison for edit-history architecture, not a drop-in Photos engine. See [fixtures](../25_TEST_SCENARIOS/photos-l08v.md).

Research 2026-11-30: web searches site:support.apple.com/guide/photos editing basics revert original, copy paste adjustments, live photo key photo trim, curves levels selective color, filters, Photographic Styles; darktable 5.6 history stack. Indexed text supported listed claims; direct opens of editing basics, curves and levels returned HTTP 429. No direct page read claimed. Unknown: exact edit serialization, rendering pipeline, HDR and ICC behavior, curve interpolation, key-frame timing, batch-paste exclusions, undo history persistence, filter coefficients and accessibility. No Mac runtime or independent reviewer.
