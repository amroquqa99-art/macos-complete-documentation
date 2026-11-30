# `visual.shadows` — Shadows

**السلوك الموثّق / Documented scope.** ظل الأيقونات جزء من تأثيرات طبقاتها؛ ظل النافذة له عقد AppKit منفصل. لا تنقل قيمًا من أحدهما إلى الآخر. / Icon effects and window shadow behavior are separate. Do not import a numeric kernel from either.

**التحقق على البناء المرجعي / Reference fixture.** التقط الأيقونة والنافذة كعينتين مختلفتين، مع ثبات الخلفية ومقياس العرض. / Use different fixtures for icon and window shadows with fixed backgrounds and scale.

**الأدلة / Evidence:** `visual.app-icon-layers`, `windows.shadow-toggle`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
