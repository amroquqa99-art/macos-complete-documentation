# Photos L08w — shared libraries and retrieval reference fixtures (not run)

Use disposable libraries and consenting test accounts with synthetic photos, nonpersonal text and generated location metadata. Record exact build, account eligibility, role, contributor ID, server timestamps, storage quota and sync state. Never use real biometric galleries or publish private assets.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| W1 | Contribute a synthetic asset; switch personal/shared/combined views | Asset moves to shared collection; inspect badge and identity |
| W2 | Invite up to five other test participants; test second library join | One shared library and six total members; UI response unmeasured |
| W3 | Modify a shared asset as participant | Participants can edit; simultaneous-edit arbitration unknown |
| W4 | Trash another participant's contribution, attempt permanent deletion | Contributor alone can permanently delete from Recently Deleted |
| W5 | Use a controlled quota-exhaustion state | Additions and edit/favorite/metadata sync stop; recovery unknown |
| W6 | Leave voluntarily with keep-all versus own-contributions option | Both choices documented; maintain iCloud session until completion |
| W7 | Remove participant with membership under seven days | Only contributed assets copied |
| W8 | Remove participant with membership over seven days | All shared assets copied |
| W9 | Test removal at exactly seven days and library deletion | Boundary unspecified; observe server clock and copy scope |
| W10 | Assign manage, add and view/comment permissions in shared album | Distinct roles; verify enforcement at service boundary |
| W11 | Enable legacy public website for synthetic album | URL grants access; documented restricted web comments |
| W12 | Create 27 album with approval versus open-link policy | Test cross-platform access; record actual mode |
| W13 | Save shared asset locally, revoke sharing | Saved personal copy remains |
| W14 | Search synthetic photo text and eligible natural-language video query | Retrieval supported; ranking and latency unknown |
| W15 | Name a test person/pet and switch library view | Combined view needed for People & Pets with shared library |
| W16 | Create custom memory and adjust feature-less preferences | Recommendation suppression, not asset deletion; actual algorithm unknown |
| W17 | Traverse library switch, sharing controls and search with VoiceOver | Record focus and announcements; no assumed oracle |

Candidate model tests do not access iCloud, process images, recognize faces, or verify Apple runtime permissions. Never infer the precise seven-day boundary from the proposed model.
