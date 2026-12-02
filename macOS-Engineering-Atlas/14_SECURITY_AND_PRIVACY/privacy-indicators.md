# `security.privacy-indicators` — Privacy Indicators

**السلوك الموثّق / Documented behavior.** عند تشغيل الكاميرا والميكروفون معًا تعرض القائمة نقطة الكاميرا الخضراء فقط؛ لا تكشف النقطة وحدها كل الموارد النشطة. قد يعرض Control Center التطبيقات التي تستخدمها. / With camera and microphone active together, the menu bar shows only the green camera dot. The dot alone cannot enumerate active resources; Control Center may show app attribution.

**رصد مرجعي / Reference fixture.** قارن ميكروفونًا فقط بكاميرا وميكروفون معًا وسجّل النقطة ونسبة النشاط للتطبيق إن ظهرت. / Compare microphone-only and simultaneous camera/microphone use; record indicator and any attribution.

**الأدلة / Evidence:** `security.indicator-policy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.location-services`: Location Services can be disabled globally or per app/system service. Significant Locations are encrypted. A menu-bar arrow indicates current location use; turning Location Services off does not prevent every third-party location inference method. **Sources:** [g27-24.location-services-27](https://support.apple.com/en-ie/guide/mac-help/mh35873/27/mac/27) · [g27-24.privacy-indicators-27](https://support.apple.com/en-ca/guide/mac-help/mchl50f94f8f/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.privacy-indicator-state`: Orange denotes microphone use, green camera use, purple system-audio recording, and an arrow location use. Only one privacy dot is shown at a time; Control Center may attribute active use to apps. **Sources:** [g27-24.privacy-indicators-27](https://support.apple.com/en-ca/guide/mac-help/mchl50f94f8f/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.background-apps-after-quit`: macOS 27 can keep an app running after its window/app is quit to complete work; a notification and Dock indication can disclose this, and the background app may retain access to sensors or personal data previously granted. **Sources:** [g27-24.background-activity-27](https://support.apple.com/en-us/125671) · [g27-24.login-items-27](https://support.apple.com/en-il/guide/mac-help/mh15189/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
