# `security.recovery-environment` — Recovery Environment

**السلوك الموثّق / Documented behavior.** بيئة Recovery مستقلة عن جلسة سطح المكتب وتوفر إصلاحًا واستعادة وإعادة تثبيت. بعض المسارات لها متطلبات اعتماد أو اتصال. / Recovery is separate from the desktop session; repair, restore and reinstall have their own prerequisites.

**رصد مرجعي / Reference fixture.** افتح أدوات الاسترداد على جهاز اختبار وسجّل ما يظهر ثم اخرج دون تعديل الأقراص. / Inventory tools on an authorized lab device and exit without disk changes.

**الأدلة / Evidence:** `security.recovery`, `security.boot-chain`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.lockdown-lifecycle`: On Mac, Lockdown Mode is enabled and disabled in Privacy & Security and requires a restart; website exceptions can be managed in Safari. Model restart and exclusion as explicit state transitions. **Sources:** [g27-24.lockdown-overview](https://support.apple.com/en-gb/105120) · [g27-24.lockdown-mac-27](https://support.apple.com/en-ie/guide/mac-help/ibrw66f4e191/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.filevault-recovery`: FileVault recovery may use the user's Apple Account or a generated 24-character alphanumeric recovery key. This is distinct from the Apple Account recovery key; a managed Mac can have organization-specific recovery handling. **Sources:** [g27-24.filevault-platform-security](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) · [g27-24.filevault-recovery-options](https://support.apple.com/en-gb/guide/mac-help/mh35881/mac) · [g27-24.filevault-login-recovery](https://support.apple.com/en-us/102633) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.startup-policy`: Apple silicon supports Full Security (default), Reduced Security and Permissive Security; policies are associated with each installed macOS instance. Critical policy changes require entering Recovery and administrator authorization. **Sources:** [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) · [g27-24.startup-security-settings](https://support.apple.com/en-euro/guide/mac-help/mchl768f7291/mac) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
