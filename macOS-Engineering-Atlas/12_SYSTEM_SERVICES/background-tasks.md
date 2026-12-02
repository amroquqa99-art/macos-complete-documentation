# `service.background-tasks` — Background Tasks

**السلوك الموثّق / Documented behavior.** Apple يصف إطار عمل للمهام الخلفية بشرط طاقة/شبكة. لا تعمّم التوقيت على مهام النظام. / Framework conditions don't imply system task scheduling.

**رصد مرجعي / Reference fixture.** راقب مهمة اختبارية تنتهي عند فقد الشبكة. / Watch a test task end when network access is lost.

**الأدلة / Evidence:** `service.bg-framework`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.background-apps-after-quit`: macOS 27 can keep an app running after its window/app is quit to complete work; a notification and Dock indication can disclose this, and the background app may retain access to sensors or personal data previously granted. **Sources:** [g27-24.background-activity-27](https://support.apple.com/en-us/125671) · [g27-24.login-items-27](https://support.apple.com/en-il/guide/mac-help/mh15189/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.background-activity-settings`: Login Items & Extensions separately manages apps that open at login and apps allowed to run background activity. Disabling background execution can affect update/sync features; it is not the same as quitting a visible window. **Sources:** [g27-24.login-items-27](https://support.apple.com/en-il/guide/mac-help/mh15189/27/mac/27) · [g27-24.background-activity-27](https://support.apple.com/en-us/125671) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
