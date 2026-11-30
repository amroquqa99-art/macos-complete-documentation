# `edge.gesture-conflict` — Gesture Conflict

**السلوك الموثّق / Documented behavior.** تتوفر أطوار للإيماءة وإعدادات تختلف حسب العتاد. أسبقية النظام مقابل التطبيق تحتاج رصدًا لكل حالة. / Gesture phases and preferences are documented; arbitration between system and app needs a per-case trace.

**رصد مرجعي / Reference fixture.** في واجهة قابلة للتمرير جرّب الإيماءات المتشابهة مع تسجيل الطرف المتلقي والإلغاء. / Capture recipient and cancellation while comparing similar gestures over a scrollable test view.

**الأدلة / Evidence:** `motion.gesture-phase`, `input.trackpad-settings`. [سجل الأدلة / Registry](../SOURCES.json).
