# `security.app-sandbox` — App Sandbox

**السلوك الموثّق / Documented behavior.** تحصر النواة وصول التطبيق المعزول؛ يعبّر entitlement عن القدرة المطلوبة وقد يظل إذن المستخدم لازمًا. / Kernel-enforced sandboxing limits access; an entitlement may still require consent.

**رصد مرجعي / Reference fixture.** افحص عمود Sandbox في Activity Monitor لتطبيق اختباري معلوم البناء؛ سجّل الإذن منفصلًا. / Use Activity Monitor to inspect a known test app and record resource permission separately.

**الأدلة / Evidence:** `security.sandbox-entitlements`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-24 — Security and privacy evidence

- `g27-24.sandbox-file-access`: App Sandbox restricts default file access; user-selected documents and App Groups extend access through explicit mechanisms, while POSIX ACLs and mandatory access controls can still deny an operation. **Sources:** [g27-24.app-sandbox](https://developer.apple.com/documentation/Security/accessing-files-from-the-macos-app-sandbox) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.security-scoped-bookmarks`: A security-scoped bookmark can preserve a user's file-access grant across app launches. A resolved resource must be accessed within the documented start/stop scope; stale bookmarks need refresh and leaked access scopes can exhaust access capacity. **Sources:** [g27-24.security-scoped-bookmarks](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox?changes=_4) · [g27-24.app-sandbox](https://developer.apple.com/documentation/Security/accessing-files-from-the-macos-app-sandbox) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
