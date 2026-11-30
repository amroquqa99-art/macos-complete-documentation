# `visual.font-weights` — Font Weights

**السلوك الموثّق / Documented behavior.** تُقدّم Apple خطوط SF وNY بصيغة variable font مع أحجام بصرية ديناميكية تسمح بالإقحام بين الأنماط حسب حجم النقطة، وتوصي بعدم تضمين خطوط النظام في التطبيق. / Apple provides SF and NY as variable fonts with dynamic optical sizes and advises against embedding system fonts.

**التحقق على البناء المرجعي / Reference fixture.** اختبر نصًا ثابتًا عند أوزان وأحجام مختلفة، مع تسجيل face وpoint size. / Use one string at different weights and sizes; log face and size.

**الأدلة / Evidence:** `visual.macos-fonts`, `visual.variable-fonts`, `visual.sf-symbols-scaling`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
