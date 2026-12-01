# `security.authentication-dialogs` — Authentication Dialogs

**السلوك الموثّق / Documented behavior.** على macOS تدعم سياسة `deviceOwnerAuthentication` المصادقة بـTouch ID أو Apple Watch أو كلمة مرور المستخدم، وتوفّر الحوار زرّ إلغاء وزرّ بديل؛ عند الإلغاء يعيد التقييم الخطأ `userCancel`. / On macOS `deviceOwnerAuthentication` supports Touch ID, Apple Watch or the user's password; the dialog exposes cancel and fallback buttons, and cancellation returns `userCancel`.

**توصية تنفيذية / Implementation requirement.** عند الإلغاء أو الخطأ لا يُنفَّذ الإجراء المحمي؛ يعامل التطبيق نتيجة التقييم كمصدر قرار وحيد. / A cancelled or failed evaluation must not perform the protected action.

**رصد مرجعي / Reference fixture.** شغّل إجراءً اصطناعيًا قابلًا للإلغاء وسجّل النتيجة فقط. / Exercise a cancellable synthetic action and collect outcome only.

**الأدلة / Evidence:** `security.auth-policy`, `hw.touch-id`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.autounlock-prerequisites`: Auto Unlock requires a compatible Mac, same Apple Account with two-factor authentication, Wi-Fi/Bluetooth, an Apple Watch passcode, and a watch that is on-wrist and unlocked. This is a wake/unlock convenience, not a replacement for FileVault or local account authentication.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-biometric-companion`: The iPhone's Face ID and Touch ID sensors are not accessible from the Mac Mirroring session. Apps that need biometric-gated actions should use companion-device authentication policies or companion-enabled Keychain access rather than assuming the iPhone sensor is forwarded.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
