# `ecosystem.airplay` — AirPlay

**السلوك الموثّق / Documented behavior.** Receiver يحدد من يمكنه الإرسال؛ العثور على الجهاز لا يعني الإذن أو بدء البث، ويمكن اشتراط كلمة مرور. / Receiver visibility, sender authorization and active stream are separate.

**رصد مرجعي / Reference fixture.** قارن مستقبلًا غير مفعّل ومستقبلًا بإذن واضح دون التقاط تسجيل حقيقي. / Compare disabled and authorized receiver states using test media.

**الأدلة / Evidence:** `ecosystem.airplay`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-exclusions`: The mirrored session does not expose iPhone camera or microphone. Some Continuity features, including Continuity Camera and AirPlay, are unavailable on the Mac while iPhone Mirroring is active; DRM providers may separately restrict video playback.
- `g27-22.airplay-receiver-authorization`: AirPlay Receiver is a distinct Mac setting. The receiver can allow the current Apple Account user, anyone on the same network or everyone; a password can be required. Discovery, authorization and an active stream are separate states.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.airplay-legacy-device-resolution`: Older iPhone, iPad and Mac models may still AirPlay to Mac at lower video resolutions when AirPlay Receiver is enabled and Allow AirPlay for is set to Everyone or Anyone on the Same Network.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
