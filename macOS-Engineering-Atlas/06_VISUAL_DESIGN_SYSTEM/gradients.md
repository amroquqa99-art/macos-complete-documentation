# `visual.gradients` — Gradients

**السلوك الموثّق / Documented scope.** `LinearGradient` يربط نقطتي مساحة الوحدة بحدود الشكل ويطبق دالة الألوان على المحور. لا تُستنتج منه ألوان خلفيات النظام. / LinearGradient maps unit-space endpoints to the filled shape and applies the color function along that axis.

**التحقق على البناء المرجعي / Reference fixture.** غيّر نسبة أبعاد شكل واحد وتحقق من محور التدرج؛ التقط ألوان الخلفيات الفعلية بصورة منفصلة. / Change aspect ratio and verify the gradient axis; capture shell gradients independently.

**الأدلة / Evidence:** `visual.gradient-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
