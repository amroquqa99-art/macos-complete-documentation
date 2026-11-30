# `input.text-selection` — Text Selection

**السلوك الموثّق / Documented behavior.** `selectedRanges` تمثيل نطاقات؛ الاختيار البصري والتركيز ليسا قيمتين متطابقتين. / Track selected ranges separately from paint and keyboard focus.

**رصد مرجعي / Reference fixture.** حدد نصًا مختلط الاتجاه، غيّر التركيز، ثم راجع الحدود والمنطوق. / Use a mixed-direction selection and compare logical range with visual highlight.

**الأدلة / Evidence:** `input.selection-api`. [سجل الأدلة / Registry](../SOURCES.json).
