# `input.accessibility-input` — Accessibility Input

**السلوك الموثّق / Documented behavior.** الإدخال البديل قد يغيّر مسار التفعيل دون تغيير وظيفة الأمر، وتعرض لوحة الاختصارات فروعًا حسب التهيئة. / Alternative input can invoke the same action through a different route; shortcut panel presence depends on configuration.

**رصد مرجعي / Reference fixture.** نفّذ نفس الأمر بلوحة المفاتيح ثم Voice Control؛ سجّل النتيجة والتركيز على حدة. / Compare semantic outcomes, focus and presentation by modality.

**الأدلة / Evidence:** `shell.overlay-shortcut-branch`, `input.voice-mode`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.osk-appearance`: Accessibility Keyboard has its own appearance choice and configurable dwell options; system appearance need not match the keyboard.
- `g27-10.slow-sticky`: Sticky Keys supports sequential modifiers and optional sound/visual feedback; Slow Keys delays key acceptance with configurable feedback.

Independent Linux candidate: Delegate Sticky Keys and Slow Keys to native supported accessibility input layer. Do not create duplicate modifier latching or delay filters. Treat physical press, accepted event, feedback and onscreen keyboard appearance independently; preserve emergency accessibility path.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.
