# `visual.distortion` — Distortion

**السلوك الموثّق / Documented scope.** SwiftUI يتيح تحويل موضع العينة بإرجاع إحداثيات المصدر لكل موضع وجهة؛ ليس هذا كشفًا لخوارزمية النظام الزجاجية. / SwiftUI’s distortion API maps each destination to a source coordinate; it does not document the system glass algorithm.

**التحقق على البناء المرجعي / Reference fixture.** طبّق إزاحة معلومة على شبكة لتمييز نطاق الإزاحة عن الطمس؛ اقس الزجاج نفسه في اختبار مستقل. / Use a known synthetic warp as a control, then measure glass separately.

**الأدلة / Evidence:** `visual.distortion-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
