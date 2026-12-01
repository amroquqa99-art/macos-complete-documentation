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

## L08w — Shared libraries, album permissions, search and memories (partial)

- `photos.l08w-library-members`: Shared Photo Library supports the organizer and up to five others; a person may join one shared library. Contribution transfers an asset from the personal collection.
- `photos.l08w-library-rights`: Participants can add, modify and trash shared assets; cloud storage is charged to the organizer.
- `photos.l08w-library-views`: The toolbar switches personal, shared and combined views; a shared-item metadata badge can be disabled.
- `photos.l08w-library-quota`: Exhausting the organizer's cloud quota blocks additions and stops synchronization of edits, favorites and metadata changes.
- `photos.l08w-library-trash`: A participant can send a shared asset to Recently Deleted; only its contributor may permanently remove it there.
- `photos.l08w-leave-voluntary`: A departing participant chooses a personal copy of all items or only their contributions; cloud sign-in and Photos sync must remain active until the operation finishes.
- `photos.l08w-leave-forced`: On removal by the creator or deletion of the library, the stated copy scope depends on membership duration: more than seven days receives all shared assets, less than seven receives only contributed items. Exactly seven days is unspecified.
- `photos.l08w-album-roles`: The album creator can assign distinct management, contribution, or viewing/commenting permissions.
- `photos.l08w-album-public`: The guide describes a public URL available to anyone possessing it; web viewers under this documented mode cannot post comments or see new comments.
- `photos.l08w-album-notify`: The creator or a manager can toggle activity notifications for reactions, comments and additions.
- `photos.l08w-album-upgrade`: The macOS 27 support article announces full-resolution sharing, additional filtering/sorting, emoji reactions and new collaboration options.
- `photos.l08w-album-link`: Albums created in macOS 27 or later support link access on Apple and non-Apple devices, with owner-selected invitation/approval or open-link access policies.
- `photos.l08w-album-saved`: Items already saved to a personal photo library remain there after the shared album is deleted or sharing stops.
- `photos.l08w-search-text`: Photos supports text-in-image search; eligible Apple Intelligence configurations also support natural-language retrieval of photos and video moments.
- `photos.l08w-people-view`: Naming a recognized person or pet updates its collection; People & Pets requires the combined-library view when Shared Photo Library is enabled.
- `photos.l08w-memory`: Memories are music-backed photo/video collections; supported Apple Intelligence configurations can create a custom memory from a text description.
- `photos.l08w-feature-less`: Users may reduce how frequently selected people, places, dates and holidays appear in memories, featured photos and the Photos widget.
- `photos.l08w-historical`: The 2022 independent Ventura review corroborates Shared Photo Library as a distinct feature alongside standard Shared Albums, collaborative edits and personal/shared/combined views.

Independent Linux proposal: model shared-library membership, contributor provenance, album role and user-saved copy as distinct entities. Authorize mutation on the service side. Preserve contributor identity through trash transitions. Handle voluntary departure separately from forced removal and explicitly flag the exactly-seven-day ambiguity; no irreversible copy/delete action on an unresolved boundary. Treat quota exhaustion as an explicit suspended-sync state, with durable pending changes and conflict review, not a claim about Apple's internal queue. Keep content-search indexes and feature-less preferences scoped to authorized libraries. Never equate recommendation suppression with deletion. See [fixtures](../25_TEST_SCENARIOS/photos-l08w.md).

Research 2026-11-30: searches Apple Photos shared library removal and quota, macOS 27 album upgrades and roles, people/pets, search, memories, feature less; Ventura independent review. Direct reads: Apple 123926 lines 28–89, 111758 lines 37–118, macOS 27 album guide lines 137–207; Ars Technica Ventura review lines 472–482. Direct requests for 124160, 148868, 27 search and 27 people guide returned HTTP 429; used only supported indexed excerpts, no numeric Shared Album quota inferred. Album guide describes Public Website mode whereas newer support article describes link access options; keep both scope labels, do not assume identical web capabilities. Exactly seven days not specified by 111758. No reference Mac or independent runtime review. Unknown: sync conflict arbitration, exact membership boundary clock, permission enforcement, search indexing and latency, memory generation and accessibility.

## G27-18 — Visual reference and measurement

- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.
- `g27-19.toolbar-layout-groups`: Toolbar controls occupy leading, center and trailing groups. Keep groups logical and limited; leading navigation and trailing critical actions remain available, center items may customize and collapse; aim for at most three groups.
- `g27-19.toolbar-overflow`: macOS automatically moves toolbar items that no longer fit into system overflow. Do not add a manual overflow menu; preserve essential leading/trailing items and test resize thresholds and customization.
- `g27-19.toolbar-style-enum`: ToolbarStyle defaults to automatic and includes unified, expanded, preference and unifiedCompact. These are distinct placement/spacing modes; no exact heights or margins are inferred from enum semantics.
- `g27-19.toolbar-item-groups`: NSToolbarItemGroup subitems are attached and dragged as a single item; the system adapts presentation to available space/settings, and a subitem action takes precedence over the group action.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-23 — Photos AI editing and Shared Albums

- `g27-23.photos-ai-editing-tools`: Clean Up removes distractions, Extend generates content beyond the original frame and Reframe changes perspective. These are AI-assisted operations with eligibility/usage gates, not deterministic filters.
- `g27-23.photos-nondestructive-crop`: crop affects the photo wherever it is used. Duplicate first to preserve the original composition; test save/revert separately.
- `g27-23.photos-synthid-27-2`: Apple's guide says **most** images created or edited with Apple Intelligence tools in macOS 27.2+ include a hidden SynthID watermark. Do not broaden “most” to “all”.
- `g27-23.photos-shared-albums-27`: upgraded Shared Albums add full-resolution sharing, filters/sorting, emoji reactions and link invitations; web contributors may participate without an Apple Account or Apple device. Older albums require explicit upgrade.
- `g27-23.apple-intelligence-eligibility` and `g27-23.review-app-ui-observations`: feature availability and reviewer imagery are not substitutes for exact point-build capture.

[Full G27-23 native-app workflows and exact image references](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts and fixtures](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).
