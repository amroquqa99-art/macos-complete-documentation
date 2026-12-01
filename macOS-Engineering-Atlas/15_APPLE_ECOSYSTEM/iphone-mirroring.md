# `ecosystem.iphone-mirroring` — iPhone Mirroring

**السلوك الموثّق / Documented behavior.** يتفاعل Mac مع iPhone مقفل قريب. Apple تذكر شروط الحساب والاتصال والمنطقة، وعدم تزامن الاستخدام مع AirPlay أو Sidecar. / Requires a nearby locked iPhone and documented account, radio and regional eligibility.

**رصد مرجعي / Reference fixture.** قارن حالة مؤهلة وفشل شرط واحد كفتح قفل الهاتف، واستخدم حساب اختبار. / Vary one prerequisite and record the surfaced result.

**الأدلة / Evidence:** `ecosystem.mirroring`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-resize`: macOS 27 supports resizing the iPhone Mirroring window for compatible iOS 27 devices/apps. Some apps adapt their layouts; others scale. App sizes can be remembered per app. View presets can restore iPhone size or choose actual/zoomed sizes.
- `g27-22.iphone-mirroring-eligibility`: The iPhone must be nearby and locked, both devices need Wi-Fi/Bluetooth and the same Apple Account, and the published proximity limit is 10 m. General feature support and the newer resizing capability have different OS/model requirements.
- `g27-22.iphone-mirroring-exclusions`: The mirrored session does not expose iPhone camera or microphone. Some Continuity features, including Continuity Camera and AirPlay, are unavailable on the Mac while iPhone Mirroring is active; DRM providers may separately restrict video playback.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
