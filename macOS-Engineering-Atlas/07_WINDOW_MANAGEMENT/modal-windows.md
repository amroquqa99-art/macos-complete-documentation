# `window.modal-windows` — Application-modal windows

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | نافذة حوار تعمل داخل جلسة AppKit مودالية للتطبيق. التاريخ مؤجل. / Dialog in an AppKit app-modal session; history pending. |
| 6–9: visuals | `runModal(for:)` يوسّط النافذة إن لم تكن ظاهرة ويجعلها ظاهرة وkey؛ الحدود والطبقة غير مقاسة. / Centers a not-yet-visible window and makes it visible and key. |
| 10–14: states and I/O | يبدأ الاستدعاء حلقة أحداث متزامنة؛ تتعامل مع أحداث النافذة المودالية، وتنتهي باستجابة عند stop أو abort. / Starts a synchronous event loop and returns a modal response on stop/abort. |
| 15–16: motion and sound | مدة الظهور وإشارات رفض التفاعل غير مرصودة. / Presentation timing and blocked-interaction feedback unobserved. |
| 17–19: dependencies and APIs | `window.sheets`, `window.focus`, `NSApplication.runModal(for:)`, `stopModal(withCode:)`, `abortModal()`. |
| 20–23: edge cases and accessibility | جرّب وصول الإدخال إلى حوار ونافذة ثانية ولوحة `worksWhenModal`؛ اختبر إغلاقًا وإلغاءً ومسارات لوحة المفاتيح. / Include a second window and the separately configurable panel; test keyboard cancellation. |
| 24–25: implementation | عرّف نطاق الحجب كسياسة للتطبيق ولا تمنع أحداث تطبيقات أخرى. افصل نتيجة المستخدم عن إظهار السطح. / Model app scope and modal result independently of surface display. |
| 26–29: evidence and acceptance | `windows.modal-loop`, `apple.appkit.panel`. فعّل الحوار في تطبيق اختبار وأرسل حدثًا لكل نافذة عادية؛ افحص أن الاستجابة لا تعود قبل إنهاء الحلقة. / Verify modal routing and return after explicit termination of the loop. |
| 30–32: status and limits | عقد `runModal` موثق؛ النوافذ المودالية على مستوى النظام وعمل الألواح الخاصة خارج نطاقه. / Public API scope; system-modal and special-panel behavior need separate verification. |
