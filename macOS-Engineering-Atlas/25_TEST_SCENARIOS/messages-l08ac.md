# Messages L08ac — reference fixtures (not run)

Use consenting test accounts, generated media, simulated locations and test documents. Record versions, participant identities, permissions, network and event timestamps. Do not collect real personal locations.

| ID | Procedure | Expected documented behavior / remaining uncertainty |
|---|---|---|
| AC1 | Compare OS 25 and 26-family iMessage clients with a shared background | Eligibility from OS 26; fallback UI unknown |
| AC2 | Select each dynamic category and image style | Documented options; motion parameters unmeasured |
| AC3 | Disable backgrounds locally, then remove selection from conversation | Local preference versus shared mutation |
| AC4 | Generate background on eligible account, inspect before confirmation | Separate creation/setting; availability and rendering unknown |
| AC5 | Deny location permission and attempt sharing | Permission required |
| AC6 | Send simulated static location, then move test source | Static map does not update |
| AC7 | Start timed sharing, expire or explicitly stop | Live grant; network and revocation timing unknown |
| AC8 | Request location without accepting on recipient | No sharing grant inferred from request |
| AC9 | Review test Check In details on supported Mac | Details depend on sender consent and availability |
| AC10 | Send project invitation, observe activity update | Shared-storage and compatible-client prerequisites |
| AC11 | Hide project from conversation details | Link and document access preserved |
| AC12 | Compare project membership and conversation membership | Independently managed authorization |
| AC13 | Search text and synthetic image contents, combine filters | Categorized results navigate to transcript position |
| AC14 | Save photo to library, inspect attachment separately | Explicit library save; media fidelity unknown |
| AC15 | Pin received content with Shared with You enabled | Elevated in shared view and search |
| AC16 | Send text format/effect to compatible and older clients | Plain-text fallback on older clients |
| AC17 | Observe background, shared content and location controls with keyboard, VoiceOver, reduced motion | Record measured behavior; no empirical oracle yet |

The accompanying tests validate an independent policy model only; no actual location, Apple service or rendering is exercised.
