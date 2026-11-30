# `visual.responsive-layout` — Responsive Layout

**السلوك الموثّق / Documented scope.** الإرشادات تربط المرونة بإعادة التحجيم والمساحات الآمنة واللغة. لا تعطي حدود عرض موحدة لواجهات macOS. / Respect safe areas and adjust to resizing and localization; no universal macOS breakpoints are specified.

**التحقق على البناء المرجعي / Reference fixture.** اختبر نافذة عند عرضين مع عناوين طويلة وعربية، وقيّم القص والفائض. / Test two widths, long labels and RTL; log clipping and overflow.

**الأدلة / Evidence:** `visual.layout-adaptivity`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
