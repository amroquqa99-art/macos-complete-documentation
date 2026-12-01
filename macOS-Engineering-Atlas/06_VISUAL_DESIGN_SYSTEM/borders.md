# `visual.borders` — Borders

**السلوك الموثّق / Documented scope.** Increase Contrast يعزز تباين بعض العناصر مثل حدود الأزرار؛ لا يثبت سمكًا موحدًا للحدود. / Increase Contrast affects controls such as button borders; no universal thickness is established.

**التحقق على البناء المرجعي / Reference fixture.** قارن حدود نوعين من الأزرار في Light وDark قبل/بعد الإعداد. / Compare two control classes in both appearances with the setting toggled.

**الأدلة / Evidence:** `visual.display-settings`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-04 — Rendering and motion contracts (partial)

- `g27-04.show-borders`: macOS 27 provides a dedicated Show Borders preference; custom SwiftUI controls can read the corresponding environment value.

Independent candidate: Resolve Show Borders independently from contrast in the candidate settings model; test both toggles and combinations. No border-width or color measurement.

[Calibration and rendering handoff](../G27_04_VISUAL_MOTION_RENDERING_CONTRACTS.md). Reference measurements remain UNKNOWN.
