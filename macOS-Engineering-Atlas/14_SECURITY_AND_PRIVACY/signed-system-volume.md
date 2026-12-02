# `security.signed-system-volume` — Signed System Volume

**السلوك الموثّق / Documented behavior.** يحمي SSV سلامة محتوى مجلد النظام باستخدام ختم، بينما يعالج FileVault سرية بيانات المستخدم. / The SSV seal protects system-volume integrity; FileVault addresses user data confidentiality.

**رصد مرجعي / Reference fixture.** اجمع وصف تركيب المجلدات للقراءة فقط. هذا لا يختبر رفض ختم غير صالح. / Collect read-only mount evidence, which does not test rejection of an invalid seal.

**الأدلة / Evidence:** `security.volume-seal`, `security.volume-encryption`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.ssv-integrity`: The Signed System Volume uses a cryptographic hash tree and Apple-signed seal to verify system-volume content; Apple silicon bootloader checks the seal before kernel handoff. APFS snapshots support rollback when updates fail. **Sources:** [g27-24.signed-system-volume](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.sip-boundary`: SIP restricts writes to protected system paths even for root. Apple silicon Kernel Integrity Protection is a separate in-memory protection; do not conflate SIP, KIP and SSV. **Sources:** [g27-24.system-integrity-protection](https://support.apple.com/en-ca/guide/security/secb7ea06b49/web) · [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
