# L04 — Less-visible behaviors, legacy surfaces and removals / السلوكيات غير الواضحة والمميزات القديمة

This is a partial discovery batch, not a complete hidden-feature inventory. / هذه دفعة جزئية لا تعني اكتشاف كل المميزات المخفية. [Machine-readable records](feature-lineage-04.json) · [Evidence registry](../SOURCES.json).

## Evidence and acceptance boundaries

- Publicly documented but obscure shortcuts are not secret APIs. Apple support article 102650 was read in full (published September 14, 2026); specific actions have their own context. Its descriptions do not establish exact behavior on build 26B131.
- Tahoe and Catalina review claims are third-party observations limited to the cited release; no reviewer experiment was repeated. Replacement of a surface is not proof that every old capability disappeared.
- Tests describe a proposed fixture, not measured output. Use disposable files, a test account/device, and synthetic clipboard values. Do not run destructive tests on personal data. Numeric timings and geometry remain unknown.
- No change to the component catalog: these are behavior-level records mapped to existing IDs.

| ID | Scope | Feature | Classification | Evidence |
|---|---|---|---|---|
| L04-001 | current-guide | dock-magnification-override | modifier-variant | `discovery.l04-01` |
| L04-002 | current-guide | dock-add-finder-item | less-visible | `discovery.l04-02` |
| L04-003 | current-guide | minimize-all-app-windows | modifier-variant | `discovery.l04-03` |
| L04-004 | current-guide | close-all-app-windows | modifier-variant | `discovery.l04-04` |
| L04-005 | current-guide | hide-other-apps | modifier-variant | `discovery.l04-05` |
| L04-006 | current-guide | new-folder-with-selection | less-visible | `discovery.l04-06` |
| L04-007 | current-guide | single-tab-toolbar-toggle | context-dependent | `discovery.l04-07` |
| L04-008 | current-guide | path-bar-toggle | less-visible | `discovery.l04-08` |
| L04-009 | current-guide | clipboard-move | modifier-variant | `discovery.l04-09` |
| L04-010 | current-guide | quick-look-slideshow | modifier-variant | `discovery.l04-10` |
| L04-011 | current-guide | open-parent-new-window | modifier-variant | `discovery.l04-11` |
| L04-012 | current-guide | focus-toolbar | accessibility | `discovery.l04-12` |
| L04-013 | current-guide | focus-drawer | legacy-name | `discovery.l04-13` |
| L04-014 | current-guide | fine-brightness | modifier-variant | `discovery.l04-14` |
| L04-015 | 26 review | launchpad-replacement | reported-replacement | `discovery.l04-15` |
| L04-016 | 26 review | iphone-app-filter | reported-variant | `discovery.l04-16` |
| L04-017 | 26 review | quick-key-collision | reported-edge-case | `discovery.l04-17` |
| L04-018 | 26 review | clipboard-history-opt-in | reported-default | `discovery.l04-18` |
| L04-019 | 10.15 review | legacy-app-launch-rejection | reported-removal | `discovery.l04-19` |
| L04-020 | 10.15 review | legacy-app-icon | reported-visual-state | `discovery.l04-20` |
| L04-021 | 10.15 or later guide | device-sync-migration | replacement | `discovery.l04-21` |
| L04-022 | 10.15 or later guide | device-sync-wifi | less-visible | `discovery.l04-22` |

## Proposed Linux implementation constraints

1. **Modifier dispatch:** resolve the active surface and selection before dispatching a chord; a single-tab Finder rule must not become an unconditional global shortcut. Preserve app/window distinction and make accessibility shortcuts configurable. Temporary modifier overrides must not overwrite persisted preferences.
2. **File operations:** treat clipboard file references, copy, move, previews and alias insertion as separate operations. Do not delete original data after failed destination writes. Test collision and permission handling separately.
3. **Launcher / search:** model app indexing, UI view and action dispatch separately. A duplicate Quick Key requires explicit disambiguation in the proposed model; do not claim Apple's current internal algorithm. Historical launcher presentation is a distinct optional compatibility mode.
4. **Clipboard:** opt-in and expiry are privacy requirements for an independent model; exclude secrets where supported and use synthetic fixtures. The reviewer-described retention interval is not a current reference token.
5. **Compatibility:** represent a file's existence separately from launch eligibility. A visible unavailable item does not imply execution support. Device sync UI and transport are independent layers; no proprietary protocol reconstruction is asserted.

## Search ledger and unresolved candidates

2026-11-30: queried Apple keyboard shortcuts, Finder file paths, screenshot controls, Hot Corners modifier gating, Focus toggles, pointer settings, 32-bit compatibility, Finder device sync and Tahoe/Catalina reviews. Opened and inspected the four cited pages. The following Apple pages yielded search excerpts but direct open returned HTTP 429; excluded from new verified registry claims pending full-text retrieval:

- https://support.apple.com/en-lb/guide/mac-help/mchlp3000/mac — modifier-gated hot corners (check existing record for overlap).
- https://support.apple.com/en-lb/guide/mac-help/mchl999b7c1a — Option-click clock Focus toggle.
- https://support.apple.com/en-euro/guide/mac-help/mh26782/27/mac/27 — screenshot clipboard, selection, shadow, thumbnail interactions.
- https://support.apple.com/en-euro/guide/mac-help/mchlp1774/27/mac/27 — pathname copy and path-bar navigation.
- https://support.apple.com/en-ie/103076 — primary 32-bit support cut-off (Catalina review evidence registered separately).

Next research: primary evidence for Launchpad replacement and specific 27 current behavior; verify 32-bit cutoff using official page; find independent historical sources for Cover Flow, Dashboard and Front Row; investigate user-reported hidden Finder shortcuts without treating reports as facts. Continue L05 without declaring L04 exhaustive.
