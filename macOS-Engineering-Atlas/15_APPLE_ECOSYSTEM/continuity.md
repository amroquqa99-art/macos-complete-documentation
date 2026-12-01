# `ecosystem.continuity` — Continuity

**السلوك الموثّق / Documented behavior.** Continuity مظلة ميزات، لا مفتاح توافق واحد؛ افحص التهيئة لكل زوج أجهزة ولكل ميزة. / Continuity is an umbrella, not a single eligibility switch.

**رصد مرجعي / Reference fixture.** سجّل إصداري الجهازين ثم اختبر ميزتين باشتراطات مختلفة. / Compare two features using the same pair of devices.

**الأدلة / Evidence:** `ecosystem.continuity`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.continuity-feature-prerequisites`: Continuity is a family of independent features, not one universal compatibility switch. Device generation, OS version, account identity, radio state, proximity, region, carrier plan and per-feature settings must be evaluated separately.
- `g27-22.handoff-entry-points`: When a supported activity is available nearby, the Handoff affordance appears at the Dock's right end (or bottom when Dock is vertical); Command-Tab can switch to the app carrying the activity. On iPhone it appears in the App Switcher; on iPad at the Dock's right end.
- `g27-22.handoff-app-eligibility`: Handoff is app-activity-driven, not a generic remote desktop. Apps must publish eligible NSUserActivity; eligibility, expiration and handoff failure are explicit API states. Unsupported apps do not gain continuation merely because devices share an account.
- `g27-22.universal-clipboard-lifetime`: Universal Clipboard behaves like ordinary copy/paste across eligible nearby Apple devices; copied content is available only for a short time. Text and media sharing is distinct from whole-file Mac-to-Mac transfer, which has a separate minimum OS requirement.
- `g27-22.airdrop-encryption-range`: AirDrop transfers are encrypted and the recipient can accept or decline. Both radios must be enabled and devices ordinarily within 10 m; after a transfer is initiated, it can continue over the internet if Bluetooth or Wi-Fi range is left.
- `g27-22.universal-control-topology`: Universal Control can connect one Mac to up to two other nearby Mac/iPad devices. Each device retains its own display and apps; the pointer crosses display boundaries and the Mac keyboard/mouse can type, drag and drop across devices.
- `g27-22.autounlock-prerequisites`: Auto Unlock requires a compatible Mac, same Apple Account with two-factor authentication, Wi-Fi/Bluetooth, an Apple Watch passcode, and a watch that is on-wrist and unlocked. This is a wake/unlock convenience, not a replacement for FileVault or local account authentication.
- `g27-22.instant-hotspot-carrier-gate`: Instant Hotspot connects an eligible Apple device to an iPhone/iPad Personal Hotspot without manually entering a password, but the provider device still needs an activated carrier plan that includes Personal Hotspot.

[Full feature matrix, image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.autounlock-legacy-watch-compatibility`: General Auto Unlock is listed at macOS High Sierra 10.13+ and watchOS 3+; Apple Watch Series 2 and earlier can use Auto Unlock with macOS Sierra 10.12+. Approving Mac administrator-password requests additionally requires watchOS 6+ and macOS Catalina 10.15+.
- `g27-22.iphone-mirroring-region-gate`: Apple's current support guide states that iPhone Mirroring is unavailable in the European Union at the time of publication and that VPN configurations blocking local networking can interfere. Region availability is mutable and must be rechecked at deployment time.
- `g27-22.instant-hotspot-provider-models`: The hotspot provider may be iPhone 5+ or supported cellular iPad: iPad Pro all, iPad 4+, iPad Air all and iPad mini all. The provider must have an activated carrier plan with Personal Hotspot; the Mac connecting device has its own model floor.
- `g27-22.airdrop-no-wifi-network`: AirDrop can work without a shared Wi-Fi network, but Wi-Fi and Bluetooth radios still need to be enabled. Do not confuse absence of a Wi-Fi access point with Wi-Fi radio disabled.
- `g27-22.handoff-facetime-version-floor`: Generic Handoff is listed from iOS 8 and OS X Yosemite, but handing off a FaceTime call requires iOS/iPadOS 16+ and macOS Ventura 13+.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
