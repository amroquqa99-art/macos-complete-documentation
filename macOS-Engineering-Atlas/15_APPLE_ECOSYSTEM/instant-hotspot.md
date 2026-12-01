# `ecosystem.instant-hotspot` — Instant Hotspot

**السلوك الموثّق / Documented behavior.** الاتصال الميسّر دون إدخال كلمة مرور يعتمد على جهاز مورّد وخطة تدعم Personal Hotspot. / Eligible connection does not replace the provider’s carrier requirement.

**رصد مرجعي / Reference fixture.** قارن ظهور نقطة مدعومة في قائمة Wi-Fi بحالة جهاز غير مؤهل. / Compare visibility under controlled provider eligibility.

**الأدلة / Evidence:** `ecosystem.hotspot`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.instant-hotspot-carrier-gate`: Instant Hotspot connects an eligible Apple device to an iPhone/iPad Personal Hotspot without manually entering a password, but the provider device still needs an activated carrier plan that includes Personal Hotspot.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.instant-hotspot-provider-models`: The hotspot provider may be iPhone 5+ or supported cellular iPad: iPad Pro all, iPad 4+, iPad Air all and iPad mini all. The provider must have an activated carrier plan with Personal Hotspot; the Mac connecting device has its own model floor.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
