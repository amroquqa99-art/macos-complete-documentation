# Macintosh classic feature archaeology — L02 / تنقيب المميزات الكلاسيكية

This batch distinguishes the 1984 training disk, early package identities, and contemporary System 7/8/9 reports from current documented behavior. See [events JSON](feature-lineage-02.json), [L01](feature-lineage-01.md) and [evidence registry](../SOURCES.json).

No historical or current runtime was executed. A linked current claim is a comparison target, not proof of uninterrupted survival or identical implementation. System package, System file, Finder, MultiFinder, machine ROM and disk provenance must be separate fixture fields.

| Event | Release scope | Feature | Component | Historical/current evidence |
|---|---|---|---|---|
| L02-001 | 1984 training | trash-staging | fs.trash | `classic.event-01` / `fs.trash` |
| L02-002 | 1984 training | trash-on-open-eject | fs.trash | `classic.event-02` / `fs.trash` |
| L02-003 | 1984 training | get-info-comments | app.finder | `classic.event-03` / UNKNOWN |
| L02-004 | 1984 training | folder-creation | app.finder | `classic.event-04` / UNKNOWN |
| L02-005 | 1984 training | view-modes | app.finder | `classic.event-05` / `finder.views` |
| L02-006 | 1984 training | desk-accessories | shell.apple-menu | `classic.event-06` / UNKNOWN |
| L02-007 | 1984 training | control-panel | app.system-settings | `classic.event-07` / UNKNOWN |
| L02-008 | 2.1 (1985) | hfs-support | history.classic-mac-os | `classic.event-08` / UNKNOWN |
| L02-009 | 3.1 (1986) | printer-distribution | history.classic-mac-os | `classic.event-09` / UNKNOWN |
| L02-010 | 5.0 (1987) | multifinder-package | arch.process-lifecycle | `classic.event-10` / UNKNOWN |
| L02-011 | 6.0 (1988) | system-finder-pair | history.classic-mac-os | `classic.event-11` / UNKNOWN |
| L02-012 | 7 (1991) | alias | fs.aliases | `classic.event-12` / `classic.alias-modern` |
| L02-013 | 7 (1991) | balloon-help | app.finder | `classic.event-13` / UNKNOWN |
| L02-014 | 7 (1991) | hide-app-windows | arch.process-lifecycle | `classic.event-14` / UNKNOWN |
| L02-015 | 7 (1991) | publish-subscribe | input.clipboard | `classic.event-15` / UNKNOWN |
| L02-016 | 8 (1997) | context-menu | shell.context-menus | `classic.event-16` / `shell.context-menu-event` |
| L02-017 | 8 (1997) | context-menu-plugins | shell.context-menus | `classic.event-17` / UNKNOWN |
| L02-018 | 8 (1997) | spring-loaded-folders | app.finder | `classic.event-18` / `classic.spring-modern` |
| L02-019 | 27 (2026) | spring-loading-current | app.finder | `classic.event-19` / `classic.spring-modern` |
| L02-020 | 9 (1999) | multiple-users | edge.user-privileges | `classic.event-20` / `classic.users-modern` |
| L02-021 | 9 (1999) | panels-mode | edge.user-privileges | `classic.event-21` / UNKNOWN |
| L02-022 | 9 (1999) | keychain | security.keychain | `classic.event-22` / `security.keychain-implementations` |
| L02-023 | 9 (1999) | software-update | service.software-update | `classic.event-23` / UNKNOWN |
| L02-024 | 9 (1999) | sherlock-2 | shell.spotlight | `classic.event-24` / UNKNOWN |

## Reconstruction notes / مواصفات إعادة التنفيذ المقترحة

- Trash: preserve object identity and original-location metadata in a staging state. Historical automatic disposal is documented only for the training scenario, not a modern requirement. Never apply legacy deletion rules to a current clone by default. Capture separate local, removable and cloud fixtures using disposable items.
- Spring-loading: expose an enable flag and configurable dwell parameter, represent idle/dragging/hover-pending/opened/cancelled states, and keep navigation separate from committing the move. Apple documents the current setting, not its exact timer implementation. Unknown values remain null. Test folder A to B, return to A, exit before dwell, release over forbidden target and cancel. Use separate 1997 and 27-family fixture traces.
- Aliases: separate reference identity from original file identity; deleting a reference must not delete the original. Do not assert equivalence to POSIX symlinks, bookmarks or hard links. Test a moved target and unavailable volume before selecting an implementation.
- Desk accessories and application lifecycle: distinguish focused surface, process existence, window visibility, system menu and auxiliary window behavior. A legacy control panel is not automatically the same component as modern System Settings.
- Account restrictions: separate policy decisions from presentation. Historical Panels UI and modern account types are not equivalent security models; never infer isolation solely from a limited launcher.
- Sherlock channels and Publish/Subscribe: retain distinct historical records; use them to prompt research on search provider selection and linked document data, without conflating them with Spotlight or Universal Clipboard.

## Evidence limitations and next work / القيود

The 1984 tour is a transcription of training material, not a verified shipping System/Finder pair. Earlymacintosh is a secondary catalog with machine/media variants; confirm primary manuals. The Los Angeles Times and Washington Post reports are period reviews, not comprehensive specifications. TidBITS July 1997 article was indexed but direct retrieval returned 403; its spring-loading evidence is provisional pending an independent archival source. Do not promote this to runtime verification. No PDF was used for these claims.

Queries included early Macintosh Finder trash and eject, early System/Finder version pairs, System 7 aliases and help, Mac OS 8 contextual menus and spring-loading, Mac OS 9 accounts and Sherlock, and 27-family Pointer Control, aliases and Users & Groups.

L02 is partial: further work must cover System 2–6 changes in detail, System 7 point releases, OS 8.1/8.5/8.6 and OS 9 point releases, historical visual fixtures, missing primary manuals, and independent corroboration. Continue L03 NeXTSTEP/Rhapsody in parallel only where dependencies permit. Do not mark classical coverage complete.
