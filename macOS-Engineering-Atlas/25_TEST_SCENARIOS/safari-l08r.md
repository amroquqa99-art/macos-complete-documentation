# Safari L08r — reference fixtures (not run)

Use synthetic local HTTPS origins and disposable profiles, test accounts and authorized devices. Record Safari/OS build, profile settings, session identifiers, storage artifacts and screenshots. Never use personal passwords or browsing data.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| R1 | Set cookie/local storage in profile A; open same origin in B | Separate website data; inspect exact storage classes |
| R2 | Visit different URLs in A/B; clear A history | Profile-specific history; sync latency unknown |
| R3 | Inspect bookmarks, passwords and privacy settings across profiles | Shared features; use synthetic credentials only |
| R4 | Enable extension in one profile | Enablement independent; process and permission behavior unknown |
| R5 | Configure Focus profile filter and switch Focus | Profile selection; existing window behavior unknown |
| R6 | Delete disposable profile after backup | Associated tabs, history and website data removed |
| R7 | Open two independently initiated private tabs at same local origin | Isolation documented; opener and popup semantics unknown |
| R8 | Download inert file in private window, close window | Not listed in browser downloads; inspect saved file independently |
| R9 | Compare history, iCloud tabs and Handoff after private navigation | Private browsing details not synchronized or handed off |
| R10 | Lock private windows manually and via screen lock/inactivity | Authentication gate; measure delay without inferring it |
| R11 | Reload with reduced privacy protections on controlled site | Documented escape hatch; measure precise scope and lifetime |
| R12 | Move tab and pin sites in two groups | Group-scoped pinning; ordering and history retention unknown |
| R13 | Share test group; modify tabs and remove authorized participant | Shared edits and revocation controls; offline conflicts unknown |
| R14 | Compare camera/location permission after iCloud sync | Sensitive permissions excluded from documented sync settings |
| R15 | Probe WebKitGTK persistent/ephemeral sessions and sandbox behavior | Candidate backend validation; not a Safari measurement |
| R16 | Inspect tab group, profile and lock UI with VoiceOver | Collect focus/announcements; no asserted oracle |

Policy tests model identity and persistence decisions only; they do not launch a browser, enforce process isolation, test credential storage or inspect actual files. A passing model is not proof of privacy or Safari equivalence.
