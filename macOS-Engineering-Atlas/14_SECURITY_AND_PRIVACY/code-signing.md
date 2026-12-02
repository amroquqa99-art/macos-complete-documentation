# `security.code-signing` — Code Signing

**السلوك الموثّق / Documented behavior.** يدعم التوقيع تحديد مصدر الكود وكشف التعديل؛ لا يضمن خلوّه من العيوب ولا يقرّر إطلاقه منفردًا. / Signing supports provenance and tamper detection; it neither proves software safe nor independently determines launch policy.

**رصد مرجعي / Reference fixture.** افحص التوقيع لنسخة موزّعة معلومة وسجّل قرار التشغيل كقياس مستقل. / Inspect the signature of a known distribution artifact separately from launch behavior.

**الأدلة / Evidence:** `security.signing`, `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.gatekeeper-first-open`: For downloaded software, Gatekeeper evaluates identified developer, notarization and whether signed content changed, and can request user approval at first open; provenance tracking is separate from visual app launch state. **Sources:** [g27-24.gatekeeper-runtime](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.code-signing-limit`: Code signing identifies a signer and detects post-signing modification. It does not establish that code is vulnerability-free or safe; signing, notarization and runtime policy are separate checks. **Sources:** [g27-24.code-signing-services](https://developer.apple.com/documentation/security/code-signing-services) · [g27-24.macos-security-overview](https://developer.apple.com/documentation/security) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
