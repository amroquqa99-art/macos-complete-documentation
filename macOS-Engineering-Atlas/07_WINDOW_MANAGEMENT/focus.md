# `window.focus` — Window focus

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | تركيز النافذة في AppKit. افصل التطبيق النشط ونافذة `key` التي تستقبل إدخال لوحة المفاتيح ونافذة `main` الخاصة بالتطبيق؛ تاريخ السلوك مؤجل. / Distinguish active app, key window and main window. History pending. |
| 6–9: visuals | ظهور نافذة أعلى غير كافٍ لمعرفة تركيزها. ألوان ومؤشرات التركيز تحتاج رصدًا مستقلًا. / Frontmost geometry does not establish focus; visual indicators need capture. |
| 10–14: states and I/O | `orderFront` يغيّر الترتيب داخل المستوى دون تغيير key أو main. `makeKeyAndOrderFront` يطلب أيضًا حالة key. / Front ordering and key acquisition are distinct operations. |
| 15–16: motion and sound | لا مدة أو صوت مقاسان لانتقال التركيز. / No measured focus transition or sound. |
| 17–19: dependencies and APIs | `window.z-order`, `window.floating-panels`; `NSWindow.isKeyWindow`, `isMainWindow`, `orderFront`, `makeKeyAndOrderFront`. |
| 20–23: edge cases and accessibility | قارن نافذتين في تطبيق نشط، ثم لوحة تستقبل نصًا. افصل تركيز VoiceOver عن حالة key في سجل النتائج. / Test two windows and a text-requiring panel; log VoiceOver focus separately. |
| 24–25: implementation | سجّل التطبيق النشط والنافذة المتلقية للإدخال والترتيب المرئي كقيم مستقلة. / Store activation, input focus and stacking separately. |
| 26–29: evidence and acceptance | `windows.focus-separation`. اجعل A نافذة key، وقدّم B عبر `orderFront` دون تغيير key/main؛ أعد الاختبار بطلب key صريح لنافذة مؤهلة. / Assert each property separately before and after the two operations. |
| 30–32: status and limits | عقد AppKit موثق؛ أولوية النقر والتركيز عبر الشاشات والتطبيقات لم تختبر على `26B131`. / Documented API; cross-app and cross-display policies untested. |
