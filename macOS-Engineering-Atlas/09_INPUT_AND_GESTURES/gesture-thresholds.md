# `input.gesture-thresholds` — Gesture Thresholds

**السلوك الموثّق / Documented behavior.** `DragGesture` قابل لضبط أقل مسافة، وLongPress زمن؛ لا تنقل هذه القيم إلى إيماءة سطح المكتب. / Recognizer thresholds are API-scoped, not shell constants.

**رصد مرجعي / Reference fixture.** اختبر نقاطًا على جانبي عتبة مكوّن معلوم، ثم افصل رصد Spaces. / Bracket an app recognizer threshold independently of a system gesture.

**الأدلة / Evidence:** `motion.drag-gesture`, `input.long-press-api`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.sidecar-gesture-recognizers`: Apple's TN3212 identifies gesture recognizers as the supported path for iPadOS 27 Sidecar touch. Code relying on tracking loops or mouseDown/mouseDragged/mouseUp requires review; do not assume synthesized mouse events cover every touch gesture.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
