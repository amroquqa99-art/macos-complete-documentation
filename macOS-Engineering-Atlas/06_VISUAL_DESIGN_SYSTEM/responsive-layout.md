# `visual.responsive-layout` — Responsive Layout

**السلوك الموثّق / Documented scope.** الإرشادات تربط المرونة بإعادة التحجيم والمساحات الآمنة واللغة. لا تعطي حدود عرض موحدة لواجهات macOS. / Respect safe areas and adjust to resizing and localization; no universal macOS breakpoints are specified.

**التحقق على البناء المرجعي / Reference fixture.** اختبر نافذة عند عرضين مع عناوين طويلة وعربية، وقيّم القص والفائض. / Test two widths, long labels and RTL; log clipping and overflow.

**الأدلة / Evidence:** `visual.layout-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.apple-kit`: Apple publishes macOS 27 UI Kits for Figma and Sketch. The June 23 announcement specifies Liquid Glass updates, expanded component and state support, naming aligned with code, improved resizing, and macOS Dark Mode.
- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
