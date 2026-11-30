# Notes L08i — reference fixtures (not run)

Use synthetic notes, disposable accounts and two authorized devices; log OS/app build, account capabilities, clock and sync state. Do not use real secrets or private notes.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| N1 | Apply two filters with any/all rules | Union/intersection; compare note IDs |
| N2 | Convert disposable folder to smart folder | Notes relocated and tagged; rollback unknown |
| N3 | Rename a tag referenced by notes and smart folders | References updated; conflict handling unknown |
| N4 | Convert tag to text in shared note | Plain text for participants; propagation unmeasured |
| N5 | Send copy and share same note, then edit | Copy static; shared note updates |
| N6 | Invite view-only/editor participants | Permission differences; offline revocation unknown |
| N7 | Attempt sharing smart folder and locked/incoming notes | Restricted; exact UI disabled states unknown |
| N8 | Try locking each supported and unsupported attachment type | Compare eligibility; no asserted internal format |
| N9 | Authenticate in one account, then close or quit | Account session closure; inactivity duration unknown |
| N10 | Change known custom password, then reset on test notes | Change updates; reset leaves previous locks |
| N11 | Delete local note and recover | Recently Deleted up to 30 days |
| N12 | Delete upgraded cloud note, inspect both devices and web | 30-day recovery, documented 40-day permanent removal; no accelerated clock assumption |
| N13 | Delete disposable other-provider note | No documented local recovery folder |
| N14 | Create On My Mac note, inspect other devices | Local only |

Candidate tests exercise rule matching, lock eligibility and credential generations only. They do not perform encryption, authentication, sync or timed deletion; do not use them as a security guarantee.
