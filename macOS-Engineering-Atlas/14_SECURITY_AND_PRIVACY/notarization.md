# `security.notarization` — Notarization

**السلوك الموثّق / Documented behavior.** خدمة Apple تفحص البرمجيات المعروضة خارج متجر التطبيقات وتصدر تذكرة عند نجاح الفحص، ويمكنها إصدار تذكرة إلغاء لاحقًا. / Apple scans software submitted from outside the App Store and issues a ticket when the scan succeeds; it can later issue a revocation ticket.

**استنتاج / Inference.** لا تُستبدل التوقيعات بالتذكرة: التوقيع وGatekeeper والتوثيق طبقات مختلفة في نفس الدليل. تخفيف التوثيق لا يمنع فحص التوقيع. / The ticket doesn't replace signing; the sources describe distinct layers rather than substitutes.

**رصد مرجعي / Reference fixture.** سجّل معلومات التذكرة المتاحة لبناء اختباري معروف دون استنتاج حكم على جميع إصداراته. / Record available ticket evidence for a known test build without generalizing to other releases.

**الأدلة / Evidence:** `security.malware-defense`, `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.gatekeeper-first-open`: For downloaded software, Gatekeeper evaluates identified developer, notarization and whether signed content changed, and can request user approval at first open; provenance tracking is separate from visual app launch state. **Sources:** [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.notarization-contract`: Notarization is an Apple malware-checking/ticket workflow for distribution; it does not replace a valid code signature or guarantee that software has no vulnerabilities. **Sources:** [g27-24.notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution?changes=_9) · [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.xprotect-layers`: Apple describes layered prevention, blocking and remediation. XProtect participates in blocking and remediation; it is not one interchangeable Gatekeeper prompt. **Sources:** [g27-24.malware-defense](https://support.apple.com/en-lamr/guide/security/-sec469d47bd8/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
