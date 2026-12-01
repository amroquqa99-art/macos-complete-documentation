# `hw.retina-rendering` — Retina Rendering

**السلوك الموثّق / Documented behavior.** AppKit يوفّر مقياس المخزن والتحويل بين الإحداثيات؛ اسم Retina لا يحدّد مخزن كل نافذة. / Use AppKit conversions rather than deriving actual backing from branding.

**رصد مرجعي / Reference fixture.** انقل نافذة اختبار بين شاشتين مختلفتي المقياس وسجّل تحويل نفس المستطيل. / Move one fixture between outputs and compare backing conversions.

**الأدلة / Evidence:** `hw.backing-scale`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.backing-scale`: AppKit exposes conversion between window points and backing pixels. backingScaleFactor is 2.0 for high-resolution scaled modes and 1.0 otherwise, but is not physical pixel density and should not drive layout calculations.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
