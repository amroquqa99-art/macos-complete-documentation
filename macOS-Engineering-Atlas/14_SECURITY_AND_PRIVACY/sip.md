# `security.sip` — SIP

**السلوك الموثّق / Documented behavior.** يقيّد SIP تعديل موارد نظام محمية حتى لعمليات root. هذا الحد مستقل عن صلاحية مسؤول الجلسة. / SIP restricts changes to protected resources even for root; administrator status is a separate boundary.

**رصد مرجعي / Reference fixture.** وثّق حالة الحماية بأداة قراءة فقط دون إجراء كتابة إلى مسار نظام. / Capture protection status using read-only inspection.

**الأدلة / Evidence:** `security.system-integrity`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.sip-boundary`: SIP restricts writes to protected system paths even for root. Apple silicon Kernel Integrity Protection is a separate in-memory protection; do not conflate SIP, KIP and SSV. **Sources:** [g27-24.system-integrity-protection](https://support.apple.com/en-ca/guide/security/secb7ea06b49/web) · [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
