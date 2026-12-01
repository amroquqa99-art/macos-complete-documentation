# `app.calculator` — Calculator

**السلوك الموثّق / Documented scope.** يدعم حسابًا أساسيًا ومتقدمًا وبرمجيًا. / Offers basic, advanced and programmer calculations.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** قارن قيمة مدخلة واحدة في وضعين وأثبت النتيجة المتوقعة مسبقًا. / Run one known expression under two eligible modes.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.calculator`. [سجل الأدلة / Registry](../SOURCES.json).

## L08af — Operational contracts (partial)

- `calculator.l08af-clear`: Delete removes the most recent digit, C clears the last entered number, and AC clears the expression.
- `calculator.l08af-repeat`: Equals repeats the previous operation on the displayed result or a new number.
- `calculator.l08af-rounding`: Decimal-place preferences affect displayed rounding rather than the stored value; trailing zeros are omitted.
- `calculator.l08af-precedence`: Scientific mode uses standard precedence with parentheses; the default angle unit is degrees and a control toggles radians.
- `calculator.l08af-memory`: Memory controls add or subtract the displayed value, recall memory and clear memory.
- `calculator.l08af-programmer`: Programmer mode permits direct bit editing and base conversion; fractional results are truncated rather than rounded.
- `calculator.l08af-rpn`: RPN is available in basic or scientific mode, with Enter and stack exchange, roll and drop operations.
- `calculator.l08af-conversion`: Conversion is available in basic and scientific modes, with input in either field and swapping of units; current currency rates require internet.
- `calculator.l08af-history`: History in basic/scientific mode supports reopening an expression, copying its expression or result, and deleting an entry.
- `calculator.l08af-notes`: Math Notes launches Notes to solve expressions and assign variables.

Independent Linux design: Maintain exact or sufficiently precise internal values independently from the display representation. Model repeat-operation state, angle mode and memory explicitly. Define programmer signedness/width/overflow separately and do not infer Apple's choices. Treat remote currency rates as timestamped external data, not static conversion constants. RPN operand order and underflow must be tested; use a bounded parser rather than eval.

Research 2026-11-30: Apple indexed guide bodies as recorded in SOURCES.json. No direct page fetch or empirical measurement for this batch; first-party evidence only. See [reference fixtures](../25_TEST_SCENARIOS/utility-apps-l08af.md). Remaining gaps: Exact numeric representation, rounding ties, percentage semantics outside the documented examples, invalid input, programmer width/signedness, overflow, history retention and accessibility.
