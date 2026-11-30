# سجل تطور المميزات / Feature lineage — batch 01

هذه الدفعة تربط تغييرات الواجهة التاريخية بالمكوّنات الحالية بدل افتراض استمرار كل ميزة. / This batch maps release-scoped changes to the existing Atlas components, not a second feature catalog. Read [machine-readable events](feature-lineage-01.json) and the [central evidence registry](../SOURCES.json).

## Rules / قواعد

- Announcement and preview evidence establishes what was publicly described, not exact shipping behavior or first-ever origin. “Introduced” means introduced in the cited release account.
- A retrospective or contemporary review is secondary evidence, not a runtime trace. An early training disk is not interchangeable with a retail System/Finder pair.
- `documented` in the current column means a claim independently describes a related behavior in the 27-family guide. It never means a continuous unbroken history or a measurement on 26B131. `unknown` means this batch has not closed the current mapping, not that the feature is missing.
- A component link groups a historical event with a research target; it does not assert identity (Dashboard vs modern widgets, Exposé vs Mission Control, for example).
- Fixture descriptions are proposed tests, not results; numerical values remain unknown.

## Events / الأحداث

| ID | Release | Feature | Change | Historical evidence | Current evidence |
|---|---|---|---|---|---|
| L01-001 | 1984 (training) | early-finder-tour | variant | `lineage.tour-variant` | UNKNOWN |
| L01-002 | 10.1 (preview) | dock-edge | changed | `lineage.dock-edge` | `dock.geometry-controls` |
| L01-003 | 10.1 (preview) | dock-app-menu | changed | `lineage.dock-menu` | `lineage.dock-current-menu` |
| L01-004 | 10.1 (preview) | menu-controls | changed | `lineage.menu-controls` | UNKNOWN |
| L01-005 | 10.1 (review) | apple-docklings | removed | `lineage.docklings` | UNKNOWN |
| L01-006 | 10.2 (announcement) | spring-loaded-folders | returned | `lineage.spring-return` | UNKNOWN |
| L01-007 | 10.3 (announcement) | finder-favorites | changed | `lineage.finder-favorites` | UNKNOWN |
| L01-008 | 10.3 (announcement) | expose-overview | introduced | `lineage.expose` | UNKNOWN |
| L01-009 | 10.4 (announcement) | spotlight-content-metadata | introduced | `lineage.spotlight` | UNKNOWN |
| L01-010 | 10.4 (announcement) | dashboard-host | introduced | `lineage.dashboard` | UNKNOWN |
| L01-011 | 10.5 (announcement) | dock-stacks | introduced | `lineage.dock-stacks` | `lineage.dock-current-stack` |
| L01-012 | 10.5 (announcement) | quick-look | introduced | `lineage.quick-look` | `spotlight.actions` |
| L01-013 | 10.5 (announcement) | spaces | introduced | `lineage.spaces` | UNKNOWN |
| L01-014 | 10.5 (announcement) | time-machine | introduced | `lineage.time-machine` | UNKNOWN |
| L01-015 | 10.7 (release) | mission-control | introduced | `lineage.mission-control` | `shell.mission-control-entry-scope` |
| L01-016 | 10.7 (release) | launchpad | introduced | `lineage.launchpad` | UNKNOWN |
| L01-017 | 10.7 (release) | fullscreen | introduced | `lineage.fullscreen` | UNKNOWN |
| L01-018 | 10.7 (release) | resume | introduced | `lineage.resume` | UNKNOWN |
| L01-019 | 10.9 (release) | finder-tabs-tags | introduced | `lineage.finder-tabs-tags` | UNKNOWN |
| L01-020 | 10.10 (retrospective) | dashboard-host | disabled-by-default | `lineage.dashboard-disabled` | UNKNOWN |
| L01-021 | 10.15 (review) | dashboard-host | removed | `lineage.dashboard-removed` | UNKNOWN |
| L01-022 | 13 (release) | stage-manager | introduced | `lineage.stage-manager` | UNKNOWN |
| L01-023 | 15 (release) | edge-tiling | changed | `lineage.tiling` | UNKNOWN |
| L01-024 | 26 (release) | spotlight-actions | changed | `lineage.spotlight-actions` | `spotlight.actions` |
| L01-025 | 27 (guide) | dock-separator-resize | documented | `lineage.dock-current-resize` | `lineage.dock-current-resize` |

## Engineering implications / الأثر الهندسي

### Dock and application lifecycle
Keep pinned references, running apps, window instances and folder references as separate objects. Moving or removing an alias must not delete a file. Implement a context action provider and a separate edge/geometry controller; do not recreate historical docklings merely because they existed. Add independent fixtures for separator resize, item drag vs window minimization, focus and force-quit confirmation. Record unknown dwell, pixel thresholds and animation parameters as null.

### Finder, drag and metadata
The historical return of spring-loaded folders demonstrates why a release timeline cannot be a cumulative union. A candidate Linux implementation should keep a pending hover timer per drag target, cancel it when leaving a target and separate navigation from committing a file operation. Test nested folders, inaccessible targets, cancellation and target disappearance. These are proposed requirements, not claims about Apple's private algorithm. Preserve file metadata/tag index and preview provider boundaries.

### Window management and widgets
Model an overview, virtual desktop, ordinary desktop tile, full-screen space and task grouping as distinct concepts. Do not conflate Exposé, Mission Control, Spaces, tiling and Stage Manager. Historical Dashboard is a distinct widget host; removal of its host does not imply removal of all widget capabilities. Linux implementation must choose a compositor or shell interface before promising cross-application fidelity.

### Search
Separate the content index, query/ranking, preview and action dispatch. Search results alone do not imply an action is authorized. Capture result selection and action invocation using the same input, locale and account state.

## Research queue / طابور البحث

1. System 1–7, Mac OS 8/9: version-pinned manuals, release notes and disk provenance; map Desk Accessories, Finder spatial behavior, aliases, Trash and menu commands.
2. Verify Jaguar spring-loading against a 27-family primary guide, including its configurable delay; the attempted regional page returned HTTP 429, so no current claim was added.
3. Investigate Dashboard removal, Launchpad replacement, Cover Flow and Docklings through additional independent sources. Keep negative claims scoped by release.
4. Fill missing releases (10.0, 10.6, 10.8, 10.11–10.14, 11–12, 14 and others); include point releases and security/architecture changes in later batches.
5. Capture reference fixtures only on a lawful, identified environment; historical videos may suggest tests but cannot establish current timings.

## Evidence acquisition / سجل البحث

2026-11-30: searched Apple Newsroom by release and feature; reviewed the GUIdebook training-tour index and contemporary Ars reviews; checked the 27-family Dock guide and Apple security/developer release listings. The 27.2.1 stable and 27.3 beta 2 reference labels remain supported. Some regional support pages returned 429. No Mac runtime, video frame measurement or independent reviewer was available.
