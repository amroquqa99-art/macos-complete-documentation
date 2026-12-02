# `security.xprotect` — XProtect

**السلوك الموثّق / Documented behavior.** يشمل XProtect كشفًا وحجبًا ومعالجة، ويمكن أن تتحدث قواعده بمعزل عن تحديث إصدار macOS. / XProtect provides detection, blocking and remediation; signature updates are independent of macOS upgrades.

**رصد مرجعي / Reference fixture.** افحص بيانات تحديثات النظام المتاحة فقط؛ هذا لا يختبر الكشف أو المعالجة. / Inventory available security update metadata; this does not exercise detection or remediation.

**الأدلة / Evidence:** `security.malware-defense`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.notarization-contract`: Notarization is an Apple malware-checking/ticket workflow for distribution; it does not replace a valid code signature or guarantee that software has no vulnerabilities. **Sources:** [g27-24.notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution?changes=_9) · [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.xprotect-layers`: Apple describes layered prevention, blocking and remediation. XProtect participates in blocking and remediation; it is not one interchangeable Gatekeeper prompt. **Sources:** [g27-24.malware-defense](https://support.apple.com/en-lamr/guide/security/-sec469d47bd8/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
