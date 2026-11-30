# `input.gesture-thresholds` — Gesture Thresholds

**السلوك الموثّق / Documented behavior.** `DragGesture` قابل لضبط أقل مسافة، وLongPress زمن؛ لا تنقل هذه القيم إلى إيماءة سطح المكتب. / Recognizer thresholds are API-scoped, not shell constants.

**رصد مرجعي / Reference fixture.** اختبر نقاطًا على جانبي عتبة مكوّن معلوم، ثم افصل رصد Spaces. / Bracket an app recognizer threshold independently of a system gesture.

**الأدلة / Evidence:** `motion.drag-gesture`, `input.long-press-api`. [سجل الأدلة / Registry](../SOURCES.json).
