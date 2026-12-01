# `fs.icloud-drive` — iCloud Drive

**السلوك الموثّق / Documented behavior.** iCloud Drive يتطلّم نفس Apple Account؛ الأجهزة التي أوقفت المزامنة لا تُحدَّث. / iCloud Drive requires the same Apple Account; disabled devices don't sync.

**رصد مرجعي / Reference fixture.** سجّل حالة المزامنة وتأثير إيقافها على ملف اختباري دون بيانات شخصية. / Record sync state and the effect of disabling sync on a test file with no personal data.

**الأدلة / Evidence:** `fs.icloud`, `fs.trash`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.airdrop-transfer-choice`: Apple positions AirDrop for a small selection of files; many-file transfers should use device sync or iCloud. A file transfer is not equivalent to a continuously synchronized shared folder.
- `g27-22.icloud-drive-sync-state`: iCloud Drive requires the same Apple Account and Sync this Mac. Finder exposes sync status. Turning iCloud Drive off on one device means that device's documents/data are not kept current; an item appearing in Finder does not prove its full bytes are local.
- `g27-22.icloud-desktop-documents-delete`: Enabling Desktop & Documents moves those folders into iCloud Drive. Deleting a synced item on one device deletes it across devices using that account; Recently Deleted retains it for 30 days. Remove Download frees local storage without deleting the cloud item.
- `g27-22.icloud-optimization-quota`: Optimize Mac Storage can keep older documents in iCloud when space is needed while retaining full local contents when space is available. If iCloud storage is full, a new document can remain on the Mac and upload when space becomes available. Third-party sync of Desktop/Documents can conflict with Apple's folder migration.
- `g27-22.icloud-sharing-permissions`: Shared files/folders distinguish Only Invited People from Anyone with the Link, Can View Only from Can Make Changes, and whether participants may add others. Stop sharing revokes access to the shared source, but a participant's independent copy may remain accessible.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
