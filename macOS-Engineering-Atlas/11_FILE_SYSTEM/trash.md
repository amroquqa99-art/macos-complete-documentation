# `fs.trash` — Trash

**السلوك الموثّق / Documented behavior.** العناصر تبقى في Trash حتى الإفراغ؛ iCloud Drive تفرغ تلقائيًا بعد 30 يومًا؛ Put Back يعيد العنصر. / Local staging persists until emptied; iCloud empties after 30 days; Put Back restores.

**رصد مرجعي / Reference fixture.** نقل ملف إلى Trash، تحقّق من Put Back، ثم افرغه بعد تأكيد الحاجة. / Move a file to Trash, verify Put Back, then empty it only after confirming the need.

**الأدلة / Evidence:** `fs.trash`, `fs.findersettings`, `fs.storage`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.icloud-desktop-documents-delete`: Enabling Desktop & Documents moves those folders into iCloud Drive. Deleting a synced item on one device deletes it across devices using that account; Recently Deleted retains it for 30 days. Remove Download frees local storage without deleting the cloud item.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
