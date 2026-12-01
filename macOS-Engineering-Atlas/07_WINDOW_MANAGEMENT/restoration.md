# `window.restoration` — Window restoration

**Scope / النطاق:** quit/relaunch and AppKit restoration / الإنهاء وإعادة التشغيل والاستعادة.

| Aspect | العربية / English |
|---|---|
| Inputs | عند الإطلاق يلجأ التطبيق إلى فئة الاستعادة، ويمرّر معرّفًا وحالة إلى `restoreWindow(withIdentifier:state:completionHandler:)`. / At launch AppKit uses the restoration class, identifier and preserved state. |
| Outcome | تُنشأ نافذة من النوع المحفوظ؛ ليست نفس مثيل النافذة السابقة. الإعداد `Close windows when quitting an application` يمنع إعادة فتح نوافذ التطبيق وفق دليل المستخدم. / The logical window is recreated, not the old object; the preference can suppress reopening. |
| Edge | اختبر معرّفًا قديمًا ومستندًا غير متاح وموضعًا على شاشة فُصلت. افصل النتيجة بين استعادة المستند والإطار وSpace. / Test stale identifiers, unavailable content and removed displays; score content and placement separately. |
| Translation | للعميل المالك استخدم معرّفًا مستقرًا ونسخة مخطط للحالة؛ لا تسمِّ حفظ الإطار في compositor استعادةً لمستند. / Persist logical identity and version the schema; compositor geometry does not restore document contents. |
| Verification | `WIN-21`: أنهِ تطبيقًا داعمًا بنافذتين، وأعد فتحه تحت الإعدادين. / Compare both quit policies with two restorable windows. |

**Evidence / الدليل:** `windows.restore-identity`; crash recovery and exact geometry are separate unmeasured cases / التعافي من التعطل والهندسة الدقيقة حالتان غير مقاستين.

## G27-01 — Golden Gate experience contracts

- `g27.restore-error`: The restoration completion callback must run even when creating a window fails.
- `g27.restore-state`: Restorable AppKit windows may retain placement and frontmost, minimized or fullscreen state; application UI identifiers and restoration callbacks are separate from document data.

Independent implementation boundary: Persist window and document identity separately. Complete every restore result once, even on error. Clamp inaccessible geometry on removed displays as a candidate Linux fallback, not Apple behavior.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.
