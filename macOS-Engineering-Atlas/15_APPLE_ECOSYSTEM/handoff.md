# `ecosystem.handoff` — Handoff

**السلوك الموثّق / Documented behavior.** يتابع نشاطًا تدعمه التطبيقات على جهاز قريب عبر مدخل ظاهر؛ حساب Apple والإعدادات اللاسلكية مشترطة. / Resume eligible app activity on a nearby device, with account and radio prerequisites.

**رصد مرجعي / Reference fixture.** افتح صفحة اختبار في Safari ثم اختبر ظهور مدخل المتابعة عند تشغيل Handoff وإيقافه. / Compare appearance of the continuation entry with Handoff on/off.

**الأدلة / Evidence:** `ecosystem.handoff`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.handoff-entry-points`: When a supported activity is available nearby, the Handoff affordance appears at the Dock's right end (or bottom when Dock is vertical); Command-Tab can switch to the app carrying the activity. On iPhone it appears in the App Switcher; on iPad at the Dock's right end.
- `g27-22.handoff-app-eligibility`: Handoff is app-activity-driven, not a generic remote desktop. Apps must publish eligible NSUserActivity; eligibility, expiration and handoff failure are explicit API states. Unsupported apps do not gain continuation merely because devices share an account.

[Full feature matrix, image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.handoff-facetime-version-floor`: Generic Handoff is listed from iOS 8 and OS X Yosemite, but handing off a FaceTime call requires iOS/iPadOS 16+ and macOS Ventura 13+.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
