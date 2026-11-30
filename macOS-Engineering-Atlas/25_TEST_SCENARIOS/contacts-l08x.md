# Contacts L08x — reference fixtures (not run)

Use isolated test accounts and synthetic cards only. Record exact OS/app build, account type, source card IDs, export hashes and provider state. Back up the disposable store before destructive tests.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| X1 | Link two cards from different accounts | Combined view, original account cards remain |
| X2 | Edit linked phone field and image separately | Information propagates; images do not necessarily propagate |
| X3 | Unlink one account card; remove test account | Other account cards remain |
| X4 | Merge duplicates within a single account | Unique information retained; conflicts unmeasured |
| X5 | Disable/re-enable an account | Local availability changes; remote deletion not inferred |
| X6 | Switch default account and create card | New card routed to selected account |
| X7 | Import test VCF/LDIF/CSV | Supported formats; round-trip fidelity unknown |
| X8 | Import test ABBU only after verified backup | Current data replaced |
| X9 | Exercise four duplicate choices and bulk application | Keep old/new/both/update; compare fields |
| X10 | Remove ordinary membership vs delete card | Distinct operations |
| X11 | Compare Exchange folder restriction | At most one folder |
| X12 | Nest and detach lists | Distinct sublist edge; cycles unmeasured |
| X13 | Edit Smart List any/all conditions and source cards | Dynamic membership across accounts |
| X14 | Import two batches | Last Import reflects latest batch |
| X15 | Change list-specific phone/email/address choice | Distribution settings separate from source card |
| X16 | Export vCard versions and privacy options | Verify serialized fields and format |
| X17 | Compare UID and REV in synthetic vCard 4.0 fixtures | Protocol reference only, not Apple support |
| X18 | Keyboard and VoiceOver traversal | Focus and announcements unmeasured |

Candidate Python tests validate independent identity and mutation policies, not Contacts or a CardDAV implementation.
