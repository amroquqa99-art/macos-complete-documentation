# `hw.power-modes` — Power Modes

**السلوك الموثّق / Documented behavior.** أوضاع Low وAutomatic وHigh مشروطة بالطراز، وقد تختلف إعدادات البطارية والمحوّل. / Energy-mode availability is model scoped, with power-source-specific preferences.

**رصد مرجعي / Reference fixture.** سجّل الوضع الابتدالي، ووثّق الخيارات المتاحة تحت مصدري الطاقة، وقارن أداء وضجيجًا متكافئين لكل وضع. أعِد الوضع الابتدائي. / Record the initial mode, inventory offered modes per power source, compare matched workloads, then restore.

**الأدلة / Evidence:** `hw.power-modes`. [سجل الأدلة / Registry](../SOURCES.json).
