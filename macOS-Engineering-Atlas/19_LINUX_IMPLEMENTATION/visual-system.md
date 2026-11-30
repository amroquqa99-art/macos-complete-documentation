# ترجمة النظام البصري / Visual design translation

**`INFERRED`** — خيارات تنفيذ مرشحة. لا تنقل وصف AppKit أو SwiftUI إلى سطوح Linux دون عقد مناسب. / Candidate implementations, not a fidelity result.

| Layer / الطبقة | Candidate / المسار | Acceptance / القبول |
|---|---|---|
| Color and appearance / اللون والمظهر | `direct`: semantic theme roles, separate accent, contrast and selection values. / أدوار دلالية وحالات مستقلة. | Measure legibility in each appearance; don't treat a visual preset as equivalent to accessibility settings. / افحص المقروئية دون خلط الإعدادات. |
| Material within app / المواد داخل التطبيق | `direct`: toolkit or renderer owns backdrop and foreground composition. / طبقات يملكها التطبيق. | Repeat with all reference backgrounds and turn on solid fallback independently. / قارِن الخلفيات والبديل الصلب. |
| Cross-window backdrop / خلفيات عبر النوافذ | `compositor` where supported; use opaque styling otherwise. / دعم compositor مشروط. | Record unavailable effects and verify keyboard/visual behavior of fallback. / تحقق من الوصول والمظهر عند غياب المؤثر. |
| Text and symbols / النص والرموز | `direct`: choose redistributable fonts and icons, measure glyph fallback, light/dark contrast and direction. / اختر أصولًا مرخصة وافحص الخط البديل. | Verify Arabic shaping and mixed text, symbol alignment, readable focus and icon labels. / اختبر تشكيل العربية والمحاذاة. |
| Geometry / الهندسة | `direct`: toolkit layout with logical coordinates, size-aware margins and appropriate safe regions. / إحداثيات منطقية ومساحات آمنة. | Reflow at multiple widths and scales; do not fit one screenshot. / اختبر إعادة التدفق بعدة عروض. |

اربط القيم المقاسة بوحداتها وعيناتها عبر [بروتوكول القياس](../22_MEASUREMENTS/visual-system.md). / Keep units, provenance and fixture identity with every measured value.

## L07b — Material adapter and capability gates

Independent proposal: a renderer first selects a semantic role and backdrop domain. Use toolkit-owned samples for within-window materials; require a compositor-owned sampling path for external backdrops. Without that capability, select an opaque semantic fallback rather than capture arbitrary other windows. Apply user accessibility preferences independently. Keep effect grouping separate from hit-testing and application action identity. Use [policy example](../26_INTERACTIVE_EXAMPLES/material_policy.py) for decisions only; it does not draw glass. HIG 35% dimming is conditional author guidance, not an engine constant. Shader, shadow, and transition coefficients remain unknown.
