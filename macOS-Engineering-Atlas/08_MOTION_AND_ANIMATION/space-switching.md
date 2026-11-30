# `motion.space-switching` — Space Switching

**المحفّز والسلوك / Trigger and behavior.** التبديل من لوحة المفاتيح أو الإيماءة، مع تأثير محتمل لإعداد Reduce Motion. لا تحسب commit من أول إطار متحرك. / Keyboard and gesture paths can switch Spaces; reduced motion can alter appearance; onset is not commit.

**سيناريو الرصد / Observation fixture.** جرّب إيماءة تكتمل وأخرى معكوسة قبل الاستقرار. قارن مع مسار لوحة المفاتيح. / Compare a completed gesture, reversal and keyboard switching.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `windows.spaces-routing`, `motion.reduced`. [سجل الأدلة / Registry](../SOURCES.json).
