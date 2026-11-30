# `motion.interruption` — Interruption

**المحفّز والسلوك / Trigger and behavior.** توثّق SwiftUI حفظ السرعة عبر حركات spring متداخلة في API معيّنة، ولا يكشف ذلك سياسة Shell. / SwiftUI documents velocity preservation for one spring API; shell interruption policies are not established.

**سيناريو الرصد / Observation fixture.** اعكس الهدف مرتين وسط الحركة وقارن حالة البداية للجزء التالي؛ أعد اختبار Dock كعينة مختلفة. / Retarget twice and measure continuity; repeat separately for the shell fixture.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.spring-overlap`. [سجل الأدلة / Registry](../SOURCES.json).
