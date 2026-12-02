# `security.secure-enclave` — Secure Enclave

**السلوك الموثّق / Documented behavior.** نظام أمني معزول له جذر ثقة مستقل؛ استخدام Touch ID لا يكشف بيانات القياس الحيوي للتطبيق. / An isolated subsystem with a separate root of trust; the application does not receive biometric material through local authentication.

**رصد مرجعي / Reference fixture.** سجّل نوع العتاد ونتيجة عملية مصادقة فقط دون استنتاج الحالة الداخلية. / Record hardware and an authentication outcome without inferring internal state.

**الأدلة / Evidence:** `security.enclave`, `security.biometric-boundary`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.filevault-hardware-boundary`: Apple silicon internal storage remains hardware-encrypted when FileVault is off; enabling FileVault adds user-credential protection to key access. Removable storage does not use the same Secure Enclave storage path. **Sources:** [g27-24.filevault-platform-security](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.startup-platform-difference`: Do not apply Apple-silicon Startup Security Utility policy semantics to every Intel Mac. Hardware, T2 presence and installed OS govern the boot chain and available controls. **Sources:** [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) · [g27-24.startup-security-settings](https://support.apple.com/en-euro/guide/mac-help/mchl768f7291/mac) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.secure-enclave-boundary`: Secure Enclave is an isolated hardware subsystem on Apple silicon Macs and Intel Macs with T2; older Intel Macs without T2 do not have the same hardware boundary. **Sources:** [g27-24.secure-enclave](https://support.apple.com/en-gb/guide/security/sec59b0b31ff/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.keychain-acl`: macOS Keychain ACLs constrain which signed apps and operations can access protected items; access can require user presence or biometric authentication, and an absent matching ACL results in denial. **Sources:** [g27-24.keychain-acl](https://developer.apple.com/documentation/security/access-control-lists) · [g27-24.secure-enclave](https://support.apple.com/en-gb/guide/security/sec59b0b31ff/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
