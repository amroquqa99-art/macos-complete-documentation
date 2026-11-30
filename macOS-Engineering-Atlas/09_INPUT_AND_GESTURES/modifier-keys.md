# `input.modifier-keys` — Modifier Keys

**السلوك الموثّق / Documented behavior.** `modifierFlags` حالة مفاتيح التعديل مع جزء خاص بالأجهزة؛ لا تعامل حالة المفتاح كنص. / Modifier flags represent logical key state, including device-dependent bits.

**رصد مرجعي / Reference fixture.** سجّل ضغط وتحرير عدة معدّلات وافصل النتيجة النصية عن flags. / Log transitions and resulting characters separately.

**الأدلة / Evidence:** `input.modifiers-api`, `input.key-routing`. [سجل الأدلة / Registry](../SOURCES.json).
