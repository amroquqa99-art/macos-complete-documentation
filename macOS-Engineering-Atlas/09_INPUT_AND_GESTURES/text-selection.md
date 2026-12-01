# `input.text-selection` — Text Selection

**السلوك الموثّق / Documented behavior.** `selectedRanges` تمثيل نطاقات؛ الاختيار البصري والتركيز ليسا قيمتين متطابقتين. / Track selected ranges separately from paint and keyboard focus.

**رصد مرجعي / Reference fixture.** حدد نصًا مختلط الاتجاه، غيّر التركيز، ثم راجع الحدود والمنطوق. / Use a mixed-direction selection and compare logical range with visual highlight.

**الأدلة / Evidence:** `input.selection-api`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.editing-deletion`: The rolling shortcut guide distinguishes word deletion, backward and forward character deletion, and app-local kill/yank behavior; support varies by application.

Independent Linux candidate: Use native text editing and IME semantics; distinguish logical ranges, grapheme clusters and visual bidi order. Do not remap terminal Control sequences globally. App-local editing clipboard behavior is not the system clipboard.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.
