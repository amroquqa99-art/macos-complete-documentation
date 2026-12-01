# `hw.display-scaling` — Display Scaling

**السلوك الموثّق / Documented behavior.** الدقة المختارة والمقياس المنطقي والبكسلات الفعلية قيم مختلفة. لا تفترض أن اختيار مساحة أكبر يغيّر قياس اللوحة. / Selected mode, logical coordinates and backing pixels are different concepts.

**رصد مرجعي / Reference fixture.** سجّل الوضع الابتدالي، وبدّل دقةً مدعومة، وسجّل إطار الشاشة ومقياسها ومقاس عينة مرسومة. أعِد الوضع الابتدائي بعد الرصد. / Record the initial mode, switch to a supported mode, capture frame, backing scale and pixel footprint, then restore the initial mode.

**الأدلة / Evidence:** `hw.displays`, `hw.backing-scale`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-07 — Typography, assets and scale (partial)

- `g27-07.gtk-scale`: GTK distinguishes fractional surface scale from integer ceiling scale-factor; widget transforms complicate logical-to-device conversion.
- `g27-07.qt-dpr`: Qt distinguishes per-window device pixel ratio from raw image pixels; moving a window between screens can change the ratio.
- `g27-07.text-size`: The 27 guide documents an Accessibility Display text-size slider separately from display resolution. App coverage and defaults are not established.

Independent Linux candidate: Separate text scale, logical geometry, device raster scale and compositor output scale. Invalidate per-output caches on display changes; use toolkit-provided transforms, not integer-only assumptions.

[Typography and display handoff](../G27_07_TYPOGRAPHY_DISPLAY.md). No reference-build measurements.

## G27-18 — Visual reference and measurement

- `g27-18.backing-scale`: AppKit exposes conversion between window points and backing pixels. backingScaleFactor is 2.0 for high-resolution scaled modes and 1.0 otherwise, but is not physical pixel density and should not drive layout calculations.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
