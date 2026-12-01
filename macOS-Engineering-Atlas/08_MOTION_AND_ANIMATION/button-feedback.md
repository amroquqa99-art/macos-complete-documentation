# `motion.button-feedback` — Button Feedback

**المحفّز والسلوك / Trigger and behavior.** توصي Apple بألا تكون الحركة وسيلة الحالة الوحيدة؛ يمكن لزر أن يميّز المظهر دون أن يبدأ انتقالًا بصريًا مقاسًا. / Apple advises against motion-only feedback. Button highlighting does not expose an animation duration.

**سيناريو الرصد / Observation fixture.** قارن pointer وkeyboard ومسار الإتاحة في نفس الزر؛ تأكد أن الاستجابة تُفهم عند إيقاف التأثير المتحرك. / Compare pointer and keyboard invocation, and preserve feedback without motion.

**القياس / Measurement.** حركة البناء `26B131` غير مرصودة؛ استخدم [بروتوكول الإطارات](../22_MEASUREMENTS/motion.md) وأعد الاختبار مع Reduce Motion. / Reference-build timing and trajectories are unobserved. Repeat with Reduce Motion.

**الأدلة / Evidence:** `motion.highlight`, `motion.guidance`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-01 — Golden Gate experience contracts

- `g27.interactive-glass`: AppKit 27 offers optional small glass deformation on click for interactive controls, not every glass surface.

Independent implementation boundary: Optional glass response cannot change hit target or repeat the action. Preserve non-motion feedback. Duration, displacement, easing and interruption remain unmeasured.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.

## G27-06 — Shared interaction semantics (partial)

- `g27-06.button-role`: HIG distinguishes normal, primary, cancel and destructive roles, which may affect styling and keyboard confirmation. It advises against assigning primary role to a destructive action.

Independent Linux candidate: Semantic role, enablement, pointer press, keyboard focus and asynchronous action state remain separate. Cancel drag-away; dispatch once on valid activation; expose accessible name and disabled reason. Never assign destructive work to an implicit Return action.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.release`: The documented ordinary control release outside its bounds does not send an action; continuous controls have separate semantics. Independent Linux candidate: Arm one target on press, permit reversible highlight, cancel outside release; revalidate action before dispatch.
- `g27-17.continuous`: Action events can be configured for mouse down, up, drag or periodic tracking; continuous delivery is configurable. Independent Linux candidate: Do not use button exactly-once policy for sliders; separate preview, commit and service acknowledgement; coalesce expensive updates.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.motion`: Apple says Liquid Glass motion can respond more strongly to direct touch than to trackpad input; motion should be purposeful, brief, optional and cancelable, and respect reduced-motion preferences.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
