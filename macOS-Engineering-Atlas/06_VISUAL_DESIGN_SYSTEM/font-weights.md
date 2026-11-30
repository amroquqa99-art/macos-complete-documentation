# `visual.font-weights` — Font Weights

**السلوك الموثّق / Documented scope.** توضح Apple أن الخط المتغير يدمج أوزانًا وأحجامًا بصرية ديناميكيًا. لا تربط وزن Cocoa أو CSS بعرض حرف ثابت. / Variable system fonts interpolate optical sizes and weights; CSS/AppKit numeric equivalence is not assumed.

**التحقق على البناء المرجعي / Reference fixture.** اختبر نصًا ثابتًا عند أوزان وأحجام مختلفة، مع تسجيل face وpoint size. / Use one string at different weights and sizes; log face and size.

**الأدلة / Evidence:** `visual.macos-fonts`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
