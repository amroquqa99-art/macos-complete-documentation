# `hw.external-displays` — External Displays

**السلوك الموثّق / Documented behavior.** امتداد الصورة أو عكسها وتحديد الرئيسية خيارات منفصلة؛ عدد الشاشات خاص بالطراز. / Mirroring, extension and main-display assignment are distinct and model constrained.

**شرط أهلية / Eligibility gate.** يجب أن يتضمّن المضيف هذه الميزة؛ سجّل الطراز الكامل وقدراته من [النظام المرجعي](../02_REFERENCE_SYSTEM.md). إن غابت الميزة، سجّل السجل كـ`UNKNOWN` معتبرًا القياس غير قابل للتطبيق، ولا تقدر نتيجة. / The reference host must actually provide the capability; record the full model and its features. If the capability is absent, record `UNKNOWN` and treat the measurement as not applicable rather than inferring a result.

**رصد مرجعي / Reference fixture.** قارن شاشتين مع تسجيل المنفذ والمحوّل ومقياس كل عرض. / Record ports, adapters, output mode and per-display scale.

**الأدلة / Evidence:** `hw.displays`, `windows.display-work-area`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.universal-control-topology`: Universal Control can connect one Mac to up to two other nearby Mac/iPad devices. Each device retains its own display and apps; the pointer crosses display boundaries and the Mac keyboard/mouse can type, drag and drop across devices.
- `g27-22.sidecar-vs-universal-control`: Sidecar makes the iPad an external Mac display (extend or mirror); Universal Control leaves iPad apps on the iPad and shares Mac input. These are different display and input topologies and must not be merged into one mode.
- `g27-22.sidecar-direct-touch-27`: With macOS 27 and iPadOS 27, Sidecar adds expanded finger touch interaction with Mac windows and menus on the iPad. Earlier behavior centered on Apple Pencil, pointer devices and a limited set of gestures; this is a versioned change, not a universal older-build capability.

[Full feature matrix, exact image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.universal-control-2015-imac-compatibility`: The Universal Control Mac list includes iMac and iMac Pro introduced in 2017 or later, plus the 27-inch Retina 5K iMac (Late 2015); other Macs are 2016+ except the 13-inch MacBook Air (2017).
- `g27-22.sidecar-touch-capability-detection`: With a touch-capable Sidecar display connected, macOS 27's touch-capability query can report touch support for all displays, not only the Sidecar display. Avoid using a per-display boolean as a guarantee that every screen has a physical touch panel.
- `g27-22.airplay-legacy-device-resolution`: Older iPhone, iPad and Mac models may still AirPlay to Mac at lower video resolutions when AirPlay Receiver is enabled and Allow AirPlay for is set to Everyone or Anyone on the Same Network.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
