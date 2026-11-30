# Finder L08a — reference procedures (not run)

Use a disposable local folder with two subfolders and synthetic files; record build, locale, filesystem case sensitivity, settings and timestamps. Never use personal files.

| ID | Procedure | Oracle |
|---|---|---|
| F01 | Sort folder by modification date, navigate away and reopen | Same sort preference |
| F02 | Click same list header twice | Opposite directions; record initial direction |
| F03 | Toggle folders-first under name sort | Folder grouping; record descending behavior |
| F04 | Resize and double-click divider, toggle list column | Record widths, visibility and persistence |
| F05 | Save query without sidebar pin, reopen criteria | Query retained, no forced pin |
| F06 | Add/change/delete matching synthetic files | Membership updates; record latency, not presumed instantaneous |
| F07 | Rename single item with Return; batch replace/add/format | Record preview, resulting names, collision and undo behavior |
| F08 | Toggle filename suggestions where available | Record capability and settings; no network/model assumptions |

Research log, 2026-11-30: searched Apple Support for Finder sort/group/view options, batch rename modes, Smart Folder criteria. Read indexed sections of mchlp1745, mchlp2804, and versioned mchlp1144. Cross-checked against existing apple.finder.guide and historical claims. Rolling guides do not establish exact 26B131 behavior. No community or archive source newly verified in this batch. Next: compare versioned guide variants, collision/undo and accessibility documentation. All reference fixtures pending.

## L08b — Transfer fixtures (not run)

Use disposable volumes and files with known hashes. Record modifier state, destination identity, dialog options and before/after hashes.

| ID | Procedure | Expected documented intent / unknown |
|---|---|---|
| F09 | Drag across volumes, repeat with Command and Option | Copy/move/copy respectively; failure recovery unknown |
| F10 | Option-Command drag | Alias created; original unchanged |
| F11 | Option-drag same-name folders with disjoint items | Merge offered |
| F12 | Repeat with differing versions of same-name file | Stop/replace; no merge |
| F13 | New Folder in writable and unavailable locations | Enabled/disabled command; error cause unknown |
| F14 | Group selected items; inject destination conflict | Group action documented; rollback unknown |

Research log 2026-11-30: query: site:support.apple.com guide mac help Finder copy move files replace merge folders undo alias iCloud download keep downloaded keyboard shortcuts. Read indexed full sections of mh26885 in en-euro and en-bh; regional copies agree but are not independent sources. No independent archive/community evidence verified. Undo, cloud errors, accessibility and Preview remain open. No runtime capture.

## L08c — Cloud fixtures (not run)

Use disposable account data and two authorized test devices; never fill a real account or remove production files. Record provider, connectivity, local hash, remote visibility and status before/after.

| ID | Procedure | Oracle |
|---|---|---|
| F15 | Cloud-only file, download, disconnect | Local access after completed download |
| F16 | Toggle Keep Downloaded with optimization enabled | Retention preference changes; eviction timing unknown |
| F17 | Remove Download on synchronized test file | Remote copy remains; compare local availability |
| F18 | Move disposable file outside synchronized namespace | Verify remote removal and local hash |
| F19 | Simulate quota failure and ineligible item separately | Distinct error indicators; retry policy unknown |
| F20 | Disconnect during upload, reconnect | Record waiting/progress/ready transitions; no assumed timing |
| F21 | Inspect status column and VoiceOver | Compare visible and spoken states; speech wording unknown |

Research log 2026-11-30: query: site:support.apple.com guide mac help iCloud Drive download keep downloaded remove download Finder status icons. Read indexed sections of versioned mchl1a02d711 and rolling mchlc994344b; UK and Latin America status guides agree. Cross-check with existing fs.icloud and ecosystem.icloud-services; regional copies are not independent. No community or archive evidence verified. Undo and accessibility behavior remain open; next Preview.
