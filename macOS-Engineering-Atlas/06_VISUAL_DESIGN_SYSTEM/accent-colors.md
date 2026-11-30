# `visual.accent-colors` — Accent Colors

**السلوك الموثّق / Documented scope.** `NSColor.controlAccentColor` يقرأ تفضيل المستخدم؛ وثائق Apple تمنع افتراض مساحة لون بعينها. / Read the current user preference via `controlAccentColor`; do not assume a color space.

**التحقق على البناء المرجعي / Reference fixture.** بدّل اللون في Appearance، ثم قارن قيمة API وعناصر التحكم دون افتراض تغير لون تحديد النص معه. / Change the accent and compare controls without assuming selection color changes in lockstep.

**الأدلة / Evidence:** `visual.accent-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
