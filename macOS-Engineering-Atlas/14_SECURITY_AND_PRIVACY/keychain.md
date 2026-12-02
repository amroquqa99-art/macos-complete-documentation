# `security.keychain` — Keychain

**السلوك الموثّق / Documented behavior.** يختلف file-based keychain عن data protection keychain في سياق الاستخدام وسياسة الوصول؛ ليس كل عنصر متزامنًا. / File-based and data protection keychains differ in context and access policy; sync is a separate item property.

**رصد مرجعي / Reference fixture.** استخدم عنصرًا اصطناعيًا وسجّل سياق المستدعي ونتيجة الطلب دون قيمة العنصر. / Use a synthetic item and record context and status without the item value.

**الأدلة / Evidence:** `security.keychain-implementations`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.filevault-recovery`: FileVault recovery may use the user's Apple Account or a generated 24-character alphanumeric recovery key. This is distinct from the Apple Account recovery key; a managed Mac can have organization-specific recovery handling. **Sources:** [g27-24.filevault-platform-security](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) · [g27-24.filevault-recovery-options](https://support.apple.com/en-gb/guide/mac-help/mh35881/mac) · [g27-24.filevault-login-recovery](https://support.apple.com/en-us/102633) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.keychain-acl`: macOS Keychain ACLs constrain which signed apps and operations can access protected items; access can require user presence or biometric authentication, and an absent matching ACL results in denial. **Sources:** [g27-24.keychain-acl](https://developer.apple.com/documentation/security/access-control-lists) · [g27-24.secure-enclave](https://support.apple.com/en-gb/guide/security/sec59b0b31ff/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
