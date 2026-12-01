# `motion.interruption` — Interruption

**المحفّز والسلوك / Trigger and behavior.** توثّق SwiftUI حفظ السرعة عبر حركات spring متداخلة في API معيّنة، ولا يكشف ذلك سياسة Shell. / SwiftUI documents velocity preservation for one spring API; shell interruption policies are not established.

**سيناريو الرصد / Observation fixture.** اعكس الهدف مرتين وسط الحركة وقارن حالة البداية للجزء التالي؛ أعد اختبار Dock كعينة مختلفة. / Retarget twice and measure continuity; repeat separately for the shell fixture.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.spring-overlap`. [سجل الأدلة / Registry](../SOURCES.json).

## L07 — Presentation continuity and cancellation

Public Core Animation contract, not an observation of Dock or WindowServer. / عقد API عام لا قياس لحركة النظام.

| Concern | Evidence-backed distinction |
|---|---|
| Model versus presentation | The target and the visible in-flight value are distinct; never edit the presentation tree. `motion.l07-trees` |
| Persistent endpoint | Explicit interpolation is not the same as a persistent model update. `motion.l07-explicit` |
| Removal | Removing an effect can reveal the stored target abruptly unless the displayed value is preserved appropriately. `motion.l07-remove` |
| Time | Layer clocks can differ and require conversion; pausing and resuming are distinct from cancellation. `motion.l07-local-time`, `motion.l07-pause` |
| Completion | A stop callback can describe removal; transaction completion is not proof of reaching the target normally. `motion.l07-stop`, `motion.l07-completion` |

**Independent proposal:** sample presentation before retargeting, allocate a monotonically increasing transition ID, reject stale completion callbacks, emit one terminal status per accepted transition, keep cancel-at-current and complete-at-target distinct, and let reduced-motion policy choose an instant transition in this model. This is an independent scalar linear model, not an Apple curve or velocity-preserving spring. It preserves position continuity (C0), not velocity continuity (C1). No default duration, coefficients, frame rate, or compositor timing inferred. See [model](../26_INTERACTIVE_EXAMPLES/motion_transition.py), [tests](../25_TEST_SCENARIOS/test_motion_transition.py) and [reference protocol](../22_MEASUREMENTS/motion.md).

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
