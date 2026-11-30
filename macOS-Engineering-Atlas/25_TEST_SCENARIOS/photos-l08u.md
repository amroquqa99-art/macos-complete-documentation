# Photos L08u — library lifecycle reference fixtures (not run)

Use a disposable library and synthetic media with known SHA-256 hashes, test accounts and no personal images or GPS data. Record exact app/OS build, storage settings, available capacity, network state, asset IDs and timestamps.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| U1 | Import synthetic photo with copying enabled and disabled | Managed versus referenced files; inspect original paths |
| U2 | Consolidate referenced file, compare before/after hashes | Managed copy; original retention and failures to observe |
| U3 | Open additional library without designating it as System Photo Library | iCloud contents do not automatically populate it |
| U4 | Designate disposable library as System Photo Library | iCloud capability; migration and merge risks unmeasured |
| U5 | Compare Download Originals with Optimize Mac Storage | Local full-resolution versus potentially smaller representation |
| U6 | Inspect optimized Live Photo on low-storage test host | Still representation may be local; offline playback unknown |
| U7 | Remove photo from normal album | Asset and other memberships retained |
| U8 | Delete photo from Smart Album after explicit confirmation | Asset moved to Recently Deleted |
| U9 | Recover synthetic deleted photo; measure 30-day boundary | Recovery available during documented window; exact clock unknown |
| U10 | Merge duplicates with distinct metadata | One asset retained; removed assets recoverable; selection algorithm unknown |
| U11 | Create Smart Album using any/all predicates, modify metadata | Dynamic membership; test mobile visibility separately |
| U12 | Export unmodified Live Photo and optional XMP | Still/video pair and sidecar; compare hashes and metadata |
| U13 | Inspect referenced items in library upload status | Items on This Mac Only; consolidation offered |
| U14 | Configure Hidden and Recently Deleted authentication | Password/Touch ID gate; actual timeout unknown |
| U15 | Share/export synthetic GPS-tagged image with location disabled | Inspect each exported file and metadata path; no privacy guarantee assumed |
| U16 | Navigate albums, deletion dialogs and settings with VoiceOver | Collect focus and announcements; no asserted oracle |

Candidate tests model identity, safe mutation and export planning only. No file copies, cloud access, actual photo rendering or macOS tests are executed by these tests.
