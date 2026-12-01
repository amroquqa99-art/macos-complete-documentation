# `hw.camera` — Camera

**السلوك الموثّق / Documented behavior.** ضوء الكاميرا المدمجة الأخضر يدل على تشغيلها؛ تأثيرات الفيديو مشروطة بالعتاد أو الإصدار. / The built-in camera light signals use; video effects have eligibility requirements.

**رصد مرجعي / Reference fixture.** افحص تشغيل كاميرا اختبار وإغلاق التطبيق ثم سجّل توقف المؤشر. / Check activity and release using a synthetic camera scene.

**الأدلة / Evidence:** `hw.camera`, `shell.control-privacy`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-exclusions`: The mirrored session does not expose iPhone camera or microphone. Some Continuity features, including Continuity Camera and AirPlay, are unavailable on the Mac while iPhone Mirroring is active; DRM providers may separately restrict video playback.
- `g27-22.continuity-camera-modes`: Treat webcam/microphone streaming separately from taking a photo or scanning a document into a Mac app. Wireless use requires nearby devices, Wi-Fi/Bluetooth and the same Apple Account; USB may require Trust This Computer/Allow accessory. Some microphone use cases require a stationary landscape iPhone with its screen off.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
