# L03 — NeXTSTEP, OPENSTEP, Rhapsody and the Aqua transition

دفعة تاريخية جزئية تربط سلوك الواجهات ومراحل التوافق والمعمارية بالمكونات الحالية، دون افتراض التطابق. / Partial historical batch connecting UI behavior, compatibility and architecture to current research targets. [Structured events](feature-lineage-03.json) · [Central evidence](../SOURCES.json).

## Evidence boundaries

The NeXTSTEP instructional book is a secondary mirror and describes 2.1/3.0; no disk was booted. The 1994 API text is a study reference, not a redistribution license. The 1997 reproduced announcement and 1998 WWDC reporting describe plans or announced capabilities, not measured outcomes. The DR2 conference paper reports experience by its authors, not ours. The 1999 server retrospective needs a primary shipping-build source. The January 2000 preview and September 2000 public beta are not interchangeable with retail 10.0. A current claim denotes a comparison or contrast, not proven continuity.

| ID | Scope | Feature | Claim | Related current evidence |
|---|---|---|---|---|
| L03-001 | NeXTSTEP 3.0 | inactive-indicator | `transition.event-01` | `dock.presentation` |
| L03-002 | NeXTSTEP 3.0 | freestanding-app-icon | `transition.event-02` | `dock.presentation` |
| L03-003 | NeXTSTEP 3.0 | file-viewer-shelf | `transition.event-03` | `finder.views` |
| L03-004 | NeXTSTEP 3.0 | file-viewer-modes | `transition.event-04` | `finder.views` |
| L03-005 | NeXTSTEP 3.0 | tear-off-menus | `transition.event-05` | UNKNOWN |
| L03-006 | NeXTSTEP 3.0 | miniwindow-restore | `transition.event-06` | `dock.presentation` |
| L03-007 | NeXTSTEP 3.0 | main-vs-key-window | `transition.event-07` | UNKNOWN |
| L03-008 | NeXTSTEP 3.0 | app-wrapper | `transition.event-08` | `fs.bundle` |
| L03-009 | OpenStep 1994 | openstep-api | `transition.event-09` | UNKNOWN |
| L03-010 | Rhapsody DR1 1997 | blue-box-compatibility | `transition.event-10` | UNKNOWN |
| L03-011 | Rhapsody DR1 1997 | blue-box-fullscreen-switch | `transition.event-11` | UNKNOWN |
| L03-012 | WWDC 1998 | carbon-migration | `transition.event-12` | UNKNOWN |
| L03-013 | WWDC 1998 | display-postscript-transition | `transition.event-13` | UNKNOWN |
| L03-014 | Rhapsody DR2 1998 | unix-and-mac-concurrency | `transition.event-14` | UNKNOWN |
| L03-015 | Mac OS X Server 1.0 1999 | server-platinum | `transition.event-15` | UNKNOWN |
| L03-016 | Mac OS X preview 2000-01 | aqua-translucency | `transition.event-16` | UNKNOWN |
| L03-017 | Mac OS X preview 2000-01 | quartz-pdf-rendering | `transition.event-17` | UNKNOWN |
| L03-018 | Mac OS X preview 2000-01 | aqua-dock-object-types | `transition.event-18` | `dock.presentation` |
| L03-019 | Mac OS X Public Beta 2000-09 | public-beta-locale-hardware | `transition.event-19` | UNKNOWN |
| L03-020 | Mac OS X Public Beta 2000-09 | protected-multitasking-beta | `transition.event-20` | UNKNOWN |

## Independent reconstruction contracts (proposed, unexecuted)

- Model application pin, process lifetime, window identity and keyboard target independently. A legacy inactive indicator must never determine current indicator polarity. Historical miniwindow and modern minimized-window destination require separate fixtures.
- For a file browser, separate item identity, navigation, reference shortcuts, package presentation and deletion. Test reference removal using temporary files and verify that the original survives. Do not assume Shelf is the modern Finder sidebar.
- Distinguish application menus, detached menu surfaces, key-window ownership and main-document ownership. Record active application and input delivery when a modal panel opens or closes.
- For compatibility, keep legacy guest execution, adapted native API and host process models separate; source compatibility does not imply binary compatibility. Do not present a Linux visual imitation as a Classic, Carbon or Cocoa runtime.
- Use independent compositor tests for text rasterization, alpha blending, clipping, and overlapping windows. The historical PDF model establishes a rendering lineage, not measured current colors, timings or optical materials.

All event-specific fixture proposals are in the JSON. No historical or 27-family runtime or quantitative measurements were obtained.

## Search and remaining work

2026-11-30: searched NeXTSTEP Workspace Manager/Shelf/Dock, OpenStep API specification, Rhapsody Blue Box/Yellow Box, Carbon announcements, DR2 academic reports, Server 1.0 history and Aqua preview/public beta. Read the eight registered source pages; MacTech's October 1997 developer release page timed out and was excluded. Next: locate original NeXT manuals with verified provenance; establish build-specific DR1/DR2 and Server 1.x chronology; inspect DP1–DP4 and public beta differences (Apple menu, Dock, Finder, window controls); confirm the current main/key-window public API and trace exact removed features. L04 can proceed in parallel with unresolved historical evidence. Do not infer complete coverage.
