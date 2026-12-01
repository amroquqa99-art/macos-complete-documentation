# `ax.rtl-layout` — RTL Layout

**السلوك الموثّق / Documented behavior.** اعكس محاذاة ومسار القراءة حيث يلزم؛ لا تعكس الصور أو الأرقام دون فهم الدلالة. / Mirror directional UI where appropriate, not every glyph or image.

**رصد مرجعي / Reference fixture.** قارن قائمة وشريط أدوات ومقاطع مرقّمة بالعربية والإنجليزية وافحص ترتيب التركيز. / Compare menus, tools and numbered text across RTL/LTR, including focus order.

**الأدلة / Evidence:** `ax.rtl-guidance`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-07 — Typography, assets and scale (partial)

- `g27-07.alignment`: Apple guidance distinguishes paragraph alignment by script from consistent item alignment in a mixed-script list.
- `g27-07.numerals`: Locale can change numeral representation, but digits within a number retain order; progress sequences can reverse with the control direction.
- `g27-07.pango-bidi`: Pango handles bidirectional text and exposes base-direction controls; do not reverse stored strings.
- `g27-07.qt-mirror`: Qt Quick supports opt-in layout mirroring with separately controlled child inheritance.

Independent Linux candidate: Separate locale, paragraph direction, layout direction and per-icon semantic mirroring. Preserve logical text order, shaping, cursor clusters and numeric values. Test mixed Arabic/Latin paths and identifiers.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.
