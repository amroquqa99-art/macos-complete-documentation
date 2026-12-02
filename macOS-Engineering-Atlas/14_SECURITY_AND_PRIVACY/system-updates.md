# `security.system-updates` — System Updates

**السلوك الموثّق / Documented behavior.** تُصدر Apple تحديثات إصدار النظام محسوبة على التحسينات والأمان. وتوثّق حماية XProtect أن تواقيع البرمجيات الخبيثة تُحدَّث آليًا وبمعزل عن تحديثات إصدار النظام، وأن التذكير بإلغاء التوثيق يجري في الخلفية. / System-version updates carry improvements and security fixes; XProtect signatures and revocation checks update independently of macOS upgrades.

**استنتاج / Inference.** لا يذكر الدليل صيغة تعريف نسخة بيانات الحماية، ولا يثبت رقم البناء وحده إصدار كل بيانات الحماية؛ لا تعميم بناءً على رقم البناء. / The sources don't define a version identifier for security data, so a build number alone cannot establish which data versions are active.

**رصد مرجعي / Reference fixture.** سجّل بناء النظام وبيانات التحديث المتاحة على جهاز اختبار قبل أي تغيير. / Record the build and available update metadata before changing the test system.

**الأدلة / Evidence:** `service.update`, `security.malware-defense`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.stable-baseline`: On 2026-12-02 Apple lists macOS 27.2.1 (26B131), released November 9, 2026, as the latest macOS version found in the security-release index. **Sources:** [g27-24.security-releases](https://support.apple.com/en-us/100100) · [g27-24.release-27-2-1](https://developer.apple.com/news/releases/release-20261109d/) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.point-update-scope`: The 27.2.1 release note describes bug fixes and security updates; it does not establish 27.3 features for the 26B131 baseline. **Sources:** [g27-24.release-27-2-1](https://developer.apple.com/news/releases/release-20261109d/) · [g27-24.security-releases](https://support.apple.com/en-us/100100) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.ssv-integrity`: The Signed System Volume uses a cryptographic hash tree and Apple-signed seal to verify system-volume content; Apple silicon bootloader checks the seal before kernel handoff. APFS snapshots support rollback when updates fail. **Sources:** [g27-24.signed-system-volume](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
