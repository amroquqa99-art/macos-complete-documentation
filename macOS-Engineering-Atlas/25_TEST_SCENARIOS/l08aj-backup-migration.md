# L08aj — Backup and migration fixtures (not executed on macOS)

Use synthetic accounts, disposable data and backup images or dedicated test destinations. Record build, settings, source/destination identities, selected data, elapsed time and outcomes. Do not erase production disks or migrate personal credentials. Candidate tests are independent, not Apple implementation measurements.

| ID | Procedure | Expected or question |
|---|---|---|
| AJ01 | Set up a disposable backup destination with and without encryption | Observe prompts, erase option and recovery password boundary |
| AJ02 | Complete initial backup then change one synthetic file | Compare versions and backup status |
| AJ03 | Cancel a run; disconnect and reconnect test destination | Verify actual completion timestamp and resumption |
| AJ04 | Observe scheduled generations on a controlled test system | Compare retention; do not infer exact pruning under capacity pressure |
| AJ05 | Compare APFS automatic backup enabled/disabled | Inspect local snapshot availability and timestamps |
| AJ06 | Restore a synthetic local snapshot without external disk | Confirm actual recovery scope |
| AJ07 | Exclude one test directory | Compare restored data with declared exclusions |
| AJ08 | Rotate two disposable destinations while changing files | Observe per-disk history and shared exclusions |
| AJ09 | Browse combined and individual destination timelines | Capture selection, loading and validated states |
| AJ10 | Restore a previous file version into a test folder | Verify original path and content digest; record conflict behavior |
| AJ11 | Exercise keyboard and VoiceOver in restore browser | Capture focus order, accessible timestamps, busy and disabled states |
| AJ12 | Discover a second disposable Mac and compare pairing challenge | Observe acceptance and rejection without revealing secrets |
| AJ13 | Select application, account and file categories | Compare preflight sizes with actual copied data |
| AJ14 | Migrate synthetic standard and administrator accounts | Observe credential setup and first-login behavior |
| AJ15 | Test same-name account collision, rename and replace on disposable data | Verify explicit choice and whether previous data can be preserved |
| AJ16 | Cancel authorization and interrupt a staged transfer | Record partial state and recovery options; no assumed transactionality |
| AJ17 | Migrate from a dedicated Time Machine backup | Confirm receiving OS remains unchanged and source untouched |
| AJ18 | Inspect a synthetic mail account after migration | Record whether account configuration is requested |
| AJ19 | Navigate setup and migration with keyboard/assistive input | Capture focus, progress and error semantics |

Direct sources: Apple 104984 and 102613, and restic 0.18.0 restore documentation. Indexed Apple sources are scoped separately in the registry; direct opens of local snapshots (UK/US), full restore (UK/US), macOS 27 migration and exclusion pages returned HTTP 429. Failed direct fetches are not new verified full-text evidence. No empirical reference results.
