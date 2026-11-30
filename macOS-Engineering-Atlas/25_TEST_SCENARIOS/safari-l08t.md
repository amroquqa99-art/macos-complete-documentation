# Safari L08t — Reading and data lifecycle reference fixtures (not run)

Use synthetic local sites, a disposable profile and test-only credentials. Record OS and Safari build, settings, account eligibility, time zone, timestamps, storage artifacts and file hashes. Never import real passwords or payment cards.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| T1 | Shift-click a test link and inspect Reading List | Linked page added; snapshot readiness independent |
| T2 | Save one article offline; disable network after completion | Offline availability documented; resource completeness unmeasured |
| T3 | Enable automatic offline saving; add a second article | Automatic saving preference; timing and failure UI unknown |
| T4 | Mark items read/unread and filter; scroll beyond article end | Filter, manual state and next-page traversal |
| T5 | Save three related articles on an eligible test account | Suggested topics documented; classifier output not guaranteed |
| T6 | Open article and nonarticle pages, toggle Reader, press Escape | Eligibility and exit controls; algorithm unknown |
| T7 | Change Reader theme, font and size; reopen another article | Last appearance choices retained |
| T8 | Compare long article contents and summaries on eligible/ineligible configurations | Feature documented; generation threshold and fidelity unmeasured |
| T9 | Clear a selected history interval after generating local synthetic records | Check navigation, searches, page snapshots and download metadata independently |
| T10 | Compare saved download file and site-owned server log after history clearing | Neither is erased by clearing browser history |
| T11 | Remove one site's data; compare other sites and shared app data | Selected removal; possible sign-out or cross-app effect |
| T12 | Close tab/window and reopen last session | Separate restoration commands; private and crash cases require separate checks |
| T13 | Toggle each AutoFill category on synthetic forms | Separate settings; record actual authorization and field recognition |
| T14 | Import synthetic bookmarks/history and inert credentials from a test file | Supported categories; inspect fidelity and protect unencrypted source |
| T15 | Hide a stable element and a changing element; restore hidden items | Reversible hiding; dynamic content behavior unmeasured |
| T16 | Render hostile synthetic article HTML in independent candidate renderer | Require no script execution or unauthorized network access; not an Apple oracle |
| T17 | Keyboard and VoiceOver traversal through Reader and history controls | Collect focus, labels and announcements; no asserted oracle |

The model tests below exercise state separation, metadata clearing and permission decisions, not browser execution, sanitization, synchronization or real offline rendering.
