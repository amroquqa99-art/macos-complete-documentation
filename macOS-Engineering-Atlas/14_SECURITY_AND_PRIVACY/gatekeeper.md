# `security.gatekeeper` — Gatekeeper

**السلوك الموثّق / Documented behavior.** يتحقق Gatekeeper من الثقة ببرنامج منزّل، ويمكن أن يختلف قرار الإطلاق عن سلامة التوقيع وحدها. / Gatekeeper evaluates downloaded software; launch policy is distinct from checking signature integrity.

**رصد مرجعي / Reference fixture.** سجّل أول فتح لنسخة موثوقة موزّعة عبر القناة المقصودة وألغِ المطالبة إن ظهرت. / Use a trusted app obtained through its intended distribution channel and capture the first-open decision or cancellation.

**الأدلة / Evidence:** `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.gatekeeper-first-open`: For downloaded software, Gatekeeper evaluates identified developer, notarization and whether signed content changed, and can request user approval at first open; provenance tracking is separate from visual app launch state. **Sources:** [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.code-signing-limit`: Code signing identifies a signer and detects post-signing modification. It does not establish that code is vulnerability-free or safe; signing, notarization and runtime policy are separate checks. **Sources:** [g27-24.code-signing-services](https://developer.apple.com/documentation/security/code-signing-services) · [g27-24.macos-security-overview](https://developer.apple.com/documentation/security) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.notarization-contract`: Notarization is an Apple malware-checking/ticket workflow for distribution; it does not replace a valid code signature or guarantee that software has no vulnerabilities. **Sources:** [g27-24.notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution?changes=_9) · [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.xprotect-layers`: Apple describes layered prevention, blocking and remediation. XProtect participates in blocking and remediation; it is not one interchangeable Gatekeeper prompt. **Sources:** [g27-24.malware-defense](https://support.apple.com/en-lamr/guide/security/-sec469d47bd8/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
