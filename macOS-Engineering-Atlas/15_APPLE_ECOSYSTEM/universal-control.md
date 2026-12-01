# `ecosystem.universal-control` — Universal Control

**السلوك الموثّق / Documented behavior.** تبقى التطبيقات على أجهزتها؛ يعبر الإدخال بين الأجهزة القريبة المؤهلة، مع الحساب نفسه و2FA وHandoff حسب الدليل. / Shares input while each device retains its screen and apps.

**رصد مرجعي / Reference fixture.** اعبر حدود العرض بين Mac وiPad وسجّل الجهاز المتلقي دون استنتاج بث شاشة. / Observe focus transfer and retain independent device identity.

**الأدلة / Evidence:** `ecosystem.universal-control`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.universal-control-topology`: Universal Control can connect one Mac to up to two other nearby Mac/iPad devices. Each device retains its own display and apps; the pointer crosses display boundaries and the Mac keyboard/mouse can type, drag and drop across devices.
- `g27-22.universal-control-reconnect`: Devices must be awake and unlocked to establish a session. After setup, eligible nearby devices can automatically reconnect; Advanced settings separately control automatic reconnect, pointer/keyboard sharing and push-through at screen edges.
- `g27-22.sidecar-vs-universal-control`: Sidecar makes the iPad an external Mac display (extend or mirror); Universal Control leaves iPad apps on the iPad and shares Mac input. These are different display and input topologies and must not be merged into one mode.

[Full feature matrix, exact image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.universal-control-2015-imac-compatibility`: The Universal Control Mac list includes iMac and iMac Pro introduced in 2017 or later, plus the 27-inch Retina 5K iMac (Late 2015); other Macs are 2016+ except the 13-inch MacBook Air (2017).

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
