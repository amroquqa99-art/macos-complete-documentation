# `visual.blur` — Blur

**السلوك الموثّق / Documented scope.** الزجاج `regular` يطمس الخلفية ويعدّل سطوعها؛ لا يحدد المصدر نوع مرشّح أو نصف قطر. / Regular glass blurs and adapts backdrop luminance; no filter coefficients are specified.

**التحقق على البناء المرجعي / Reference fixture.** استخدم أنماط خطوط متدرجة التردد؛ سجّل نتيجة كل مقياس شاشة دون تسمية المرشح الداخلي. / Use line patterns at multiple frequencies and label results by display scale.

**الأدلة / Evidence:** `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Backdrop sampling ownership

`visual.l07b-backdrop-domain` distinguishes AppKit's standard-material within-window and behind-window modes. The former samples content inside the same window; the latter depends on desktop or other-window content. Do not assume SwiftUI glass uses identical internal rendering. Test both domains with distinct synthetic patterns, then capture toolbars and popovers separately.
