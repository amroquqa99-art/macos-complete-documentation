# `security.filevault` — FileVault

**السلوك الموثّق / Documented behavior.** تشفير التخزين الداخلي على Apple silicon موجود حتى عند إيقاف FileVault؛ تشغيله يضيف حماية بيانات اعتماد المستخدم إلى إتاحة مفتاح وحدة التخزين. / Internal storage is encrypted even with FileVault off on Apple silicon; enabling FileVault adds a user credential requirement to key protection.

**رصد مرجعي / Reference fixture.** على جهاز اختباري مُهيّأ مسبقًا افصل حالة إعداد FileVault عن مطالبة فتح القرص، دون تصوير كلمة المرور أو مفتاح الاسترداد. / On a preconfigured lab Mac, distinguish setting state from the unlock prompt without recording secrets.

**الأدلة / Evidence:** `security.volume-encryption`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.filevault-hardware-boundary`: Apple silicon internal storage remains hardware-encrypted when FileVault is off; enabling FileVault adds user-credential protection to key access. Removable storage does not use the same Secure Enclave storage path. **Sources:** [g27-24.filevault-platform-security](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.filevault-recovery`: FileVault recovery may use the user's Apple Account or a generated 24-character alphanumeric recovery key. This is distinct from the Apple Account recovery key; a managed Mac can have organization-specific recovery handling. **Sources:** [g27-24.filevault-platform-security](https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1) · [g27-24.filevault-recovery-options](https://support.apple.com/en-gb/guide/mac-help/mh35881/mac) · [g27-24.filevault-login-recovery](https://support.apple.com/en-us/102633) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
