# `input.text-selection` — Text Selection

**السلوك الموثّق / Documented behavior.** `selectedRanges` تمثيل نطاقات؛ الاختيار البصري والتركيز ليسا قيمتين متطابقتين. / Track selected ranges separately from paint and keyboard focus.

**رصد مرجعي / Reference fixture.** حدد نصًا مختلط الاتجاه، غيّر التركيز، ثم راجع الحدود والمنطوق. / Use a mixed-direction selection and compare logical range with visual highlight.

**الأدلة / Evidence:** `input.selection-api`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.editing-deletion`: The rolling shortcut guide distinguishes word deletion, backward and forward character deletion, and app-local kill/yank behavior; support varies by application.

Independent Linux candidate: Use native text editing and IME semantics; distinguish logical ranges, grapheme clusters and visual bidi order. Do not remap terminal Control sequences globally. App-local editing clipboard behavior is not the system clipboard.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.

## G27-17 — Control microstates (partial)

- `g27-17.text-input`: Custom text views can implement NSTextInputClient, including marked-text handling and command dispatch. Independent Linux candidate: Keep IME composition, committed text, selection and undo history separate; no global keyboard remap that consumes composing input.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.
