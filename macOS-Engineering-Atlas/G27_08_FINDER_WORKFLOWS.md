# G27-08 — Finder workflows and Linux implementation contracts

Target 27.2.1 / 26B131; partial documentary specification. No reference Mac measurements. Existing Finder L08a–c cover view sorting, Smart Folders, rename, transfer modifiers, merge and cloud statuses. Do not replace those scoped contracts with guesses. New evidence g27-08.*: direct Apple sidebar guide, indexed Apple toolbar/settings/path/tags/Quick Look excerpts (HTTP 429 on direct opens); direct GIO move/replace/trash docs, candidate APIs only. Installed GLib/GVfs versions and capabilities not measured.

## Window and navigation model

Each window has stable ID, active tab, location URI/provider, ordered back/forward history, view mode, sort/group, selection IDs, focus, scroll position, toolbar/sidebar/status/preview visibility and per-location preferences. A tab has separate navigation history. Preserve identities on view change where feasible; actual macOS preservation needs observation. Sidebar sections have ordered favorite IDs, capability-gated destinations, collapsed/expanded state, independent width and visibility. Toolbar hiding also hides sidebar and moves status bar to top per Apple guide; whether subsequent toolbar reveal restores all previous states is unmeasured. Sidebar removal is bookmark deletion only; drag-to-Favorites is not a move into a folder. Path bar has ancestor navigation and separate contextual action target. Candidate location identity is provider-specific, not string-path equality; bookmarks handle renamed/missing targets and permission revocation.

| Mode | Representation and independent state | Capture focus |
|---|---|---|
| Icon | icon grid, labels, selection, grouping, icon size and spacing | drag target, rubber-band selection, clipping |
| List | rows, headers, column visibility/width, sort direction, group expansion | keyboard range selection, header actions, tag editor |
| Column | ordered ancestor columns, per-column selection and horizontal viewport | hierarchical navigation, divider fit, focus continuity |
| Gallery | active preview with thumbnail strip, selection and metadata | scrubber, async preview replacement, zoom/fit |
| Search | query, scope, filters, result projection, generation and indexing coverage | result navigation, partial/error state, saved query |
| Quick Look | selection ordering, active item, single/grid/fullscreen, pending provider, edit intent | Space toggle, last selected first, Command-Return grid |

Actual dimensions, spacing, shadows, typography metrics, thumbnail sizes, animation curves, frame pacing and defaults on reference build are UNKNOWN. Use G27-04 capture protocol and G27-06 semantic controls. Capture each mode with narrow/wide windows, many files, mixed Arabic/Latin, hidden extensions, external storage, dark/light, keyboard and accessibility variants. Do not infer exact stock behavior from Linux candidate model.

## Search, tags and preview

Represent query as scope + typed filter expression + provider/capability + generation; saved searches are live result projections, not directories. Default scope preference separate from current query. Never expose excluded directories or private provider results. Surface index coverage, offline, pending, stale, error and empty states distinctly. Candidate LocalSearch/indexer or filesystem traversal can be selected after benchmarking, with bounded cancellation. Preserve tag identity independent of color/name, allow multiple tags, optional folder tint, List tag-column editor. Metadata storage can use supported xattrs or a local index; document persistence, renames, cross-volume transfer and remote incompatibility. Do not claim interoperability with Apple tags or aliases.

Quick Look selection uses last-selected-first according to the 27 indexed guide. Use provider registry keyed by MIME/actual type and revision, asynchronous cancellation, bounded resource and thumbnail caches; revoke access on owner dismissal or device loss. No execute-on-preview, macros or arbitrary script loading; isolate untrusted parsers and do not download cloud content without appropriate permission. Read-only preview by default, edit/markup explicit transaction. Unsupported file shows metadata and reason, not fabricated preview. Edit conflict must be handled separately. Candidate rendering can use sandboxed image/PDF/media adapters; GNOME Sushi is an investigation candidate, not tested parity.

## Transfer state machine and ownership

Intent (copy/move/alias/trash/rename) -> capability and identity preflight -> conflict decision -> execute -> verify -> finish / partial / cancelled / failed. A drag preview never mutates files; commit only on valid drop. Retain modifier rules from finder.l08b-copy/alias/merge. Use stable operation IDs and progress for each item; do not label a partial batch successful. Native same-filesystem move may be atomic depending on backend; don't assume atomicity. Explicit independently implemented cross-volume move: stage copy, verify content and relevant metadata according to policy, revalidate source identity/revision and destination, only then request source removal; on interruption or deletion failure keep copies and report incomplete move. GIO move may use its own copy/delete fallback; do not call it when this stricter staged policy is required without disabling fallback or implementing separate safe copy. Directory fallback requires explicit recursive plan, permissions and cycle checks; do not traverse symlinks implicitly. Backend capability probe determines supported operations.

Collision choices use expected destination identity/revision. Rename or keep-both must validate names under target backend semantics; no implicit overwrite. Replace requires explicit approval and fresh identity/revision, not just matching filename. GIO replace ETag is backend-dependent; do not advertise full transactions where unavailable. Backup failure does not authorize dropping backup requirement. Trash capability varies by mount: do not substitute permanent deletion automatically. Undo is an explicit journal of reversible operations, not promise of full rollback. Cloud eviction, sync deletion and local Trash are separate intents; retain L08c boundaries. No real filesystem modifications performed in this research round.

## Implementation options and performance

Candidate GTK/libadwaita application with shared location/selection/query models, GIO/GVfs async adapters for local and supported remote mounts, shell integration for launch/desktop entry only. Nautilus extension or fork evaluation versus standalone application should compare support for Column/Gallery and independent Quick Look, not assume a theme can add missing navigation modes. Probe available APIs and pin versions before choosing. UI thread cannot perform unbounded enumeration/thumbnail decode/hash; paginate, cancel outdated generations, prioritize visible rows, bound worker concurrency/cache memory and avoid busy polling. Benchmark cold/warm open, first visible items, scroll frame intervals, preview latency, large directories (1k/10k/100k synthetic entries), remote disconnect and concurrent transfer with identical synthetic data. Candidate test sizes, not Apple limits. Compare stock Linux baseline and reference Mac separately, record hardware and workload.

## Reference fixtures (not executed)

F01–F04: four view modes, selection/focus/history persistence, independent tabs and header sorting.
F05–F08: resize sidebar, collapse section, toolbar hide/show/status relocation, add/remove file/folder/app favorite without mutating original.
F09–F11: ancestor path-bar menu, pathname copy and stale target; keyboard and RTL.
F12–F15: default scope/current scope, saved query live membership, excluded and offline index roots, stale query response.
F16–F18: multiple tags, folder tint, Tags column edit; cross-volume metadata capability.
F19–F22: multi-selection Quick Look, last item first, grid shortcut, unsupported/cancelled preview, media/markup and source revision conflict.
F23–F26: copy/move modifiers, same-name directory merge choice, destination changed after approval, backup failure.
F27–F30: cross-volume staged move interruption, verification failure, source changed, source delete failure; partial batch result.
F31–F34: unavailable Trash, symlink cycle, external disconnect during copy/preview, cloud eviction versus synced removal.
F35–F38: large-folder enumeration, thumbnail workload, concurrent transfer under GPU/CPU load, reduced-motion/RTL/assistive input comparison.

Record source/destination fixtures and digests, permissions, mount/provider, action trace, frame/latency data and resulting file identity; use disposable data only. Synthetic policy tests do not establish real GIO or Mac behavior. G27-05 remains hardware-blocked. All acceptance OPEN. Next System Settings control inventory and service bindings.

Sources: Apple [sidebar](https://support.apple.com/en-euro/guide/mac-help/mchl83c9e8b8/27/mac/27), [toolbar](https://support.apple.com/en-euro/guide/mac-help/mchlp3011/27/mac/27), [Quick Look](https://support.apple.com/en-gb/guide/mac-help/mh14119/27/mac/27), [settings](https://support.apple.com/en-by/guide/mac-help/mchlp2803/27/mac/27); [GIO move](https://docs.gtk.org/gio/method.File.move.html), [replace](https://docs.gtk.org/gio/method.File.replace.html). See registry for access status.
