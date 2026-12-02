# `security.secure-boot` — Secure Boot

**السلوك الموثّق / Documented behavior.** على Mac بـApple silicon تبدأ الثقة من Boot ROM الذي يشغّل الشيفرة من الجذر، ويتحقق LLB من التواقيع ويحمّل LocalPolicy الموقّع من Secure Enclave، ويتحقق iBoot من ختم مجلد النظام الموقّع قبل تسليم التحكم للنواة. / On Apple silicon the chain of trust starts in the Boot ROM; LLB verifies signatures and loads the Secure Enclave–signed LocalPolicy; iBoot verifies the signed system volume seal before handing control to the kernel.

**استنتاج / Inference.** لا يذكر الدليل ما يُكشف بعد الوصول إلى شاشة الدخول؛ لا يجوز وصف نتائج كل تحقق داخلي بأنها مرئية للمستخدم. / The guide doesn't describe what is exposed after login, so internal verification results must not be described as user-visible.

**رصد مرجعي / Reference fixture.** وثّق المنصة والبناء ومسار بدء تشغيل عادي دون تغيير السياسة. / Record platform, build and normal startup without changing policy.

**الأدلة / Evidence:** `security.boot-chain`, `security.volume-seal`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.stable-baseline`: On 2026-12-02 Apple lists macOS 27.2.1 (26B131), released November 9, 2026, as the latest macOS version found in the security-release index. **Sources:** [g27-24.security-releases](https://support.apple.com/en-us/100100) · [g27-24.release-27-2-1](https://developer.apple.com/news/releases/release-20261109d/) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.startup-policy`: Apple silicon supports Full Security (default), Reduced Security and Permissive Security; policies are associated with each installed macOS instance. Critical policy changes require entering Recovery and administrator authorization. **Sources:** [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) · [g27-24.startup-security-settings](https://support.apple.com/en-euro/guide/mac-help/mchl768f7291/mac) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.startup-platform-difference`: Do not apply Apple-silicon Startup Security Utility policy semantics to every Intel Mac. Hardware, T2 presence and installed OS govern the boot chain and available controls. **Sources:** [g27-24.startup-security-deployment](https://support.apple.com/guide/deployment/startup-security-dep5810e849c/1/web/1.0) · [g27-24.startup-security-settings](https://support.apple.com/en-euro/guide/mac-help/mchl768f7291/mac) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
