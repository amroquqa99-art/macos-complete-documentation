# ترجمة الحركة إلى Linux / Motion translation

`INFERRED`: هذه فرضيات تنفيذ مستقل، ولا تعطي معاملات Apple أو تدّعي تطابقها. / Independent implementation hypotheses; no Apple model is inferred.

| Surface / السطح | Candidate / المسار | Validation / التحقق |
|---|---|---|
| Hover, selection, progress / التحويم والاختيار والتقدم | `direct` in toolkit-owned UI. Separate semantic state, hit-testing and interpolation. / افصل حالة العنصر عن الرسم. | Reversal and cancel don't activate controls; select and report task progress even without motion. / افحص الإلغاء واستقلال الحالة. |
| Dock and window transitions / Dock والنوافذ | `shell` or `compositor` for windows across processes; toolkit-only for owned surfaces. / صلاحية الرسم تعتمد على مالك السطح. | Check interruption, input target, masking, and destination on each display. / افحص الإلغاء والوجهة عبر الشاشات. |
| Scroll and gestures / التمرير والإيماءات | `direct` inside apps; `compositor` for workspace gestures. Keep input phases, momentum and physical position independently observable. / افصل الضغط والانتهاء والقصور. | Compare devices and verify bounds; cancel should not commit workspace or drop state. / افحص العتاد والإلغاء. |
| Reduce Motion / تقليل الحركة | `direct` or `shell` by owner; honor host accessibility policy where exposed. / اقرأ الإعداد من مالك الواجهة. | Keep labels, keyboard focus and task outcomes while disabling or simplifying effects. / لا تعتمد على الحركة وحدها للدلالة. |

اعتمد مسارين قبل دمج الحركة: نتيجة وظيفية قابلة للاختبار، ثم انتقال بصري قابل للإلغاء. عند عكس انتقال، احسب نقطة البداية من القيمة الحالية المعروضة بدل القفز إلى نقطة الانطلاق القديمة؛ معيار السرعة يعتمد على مقارنة مستقلة. / Validate functional outcome first, then cancelable presentation. Retarget from the currently presented value; velocity matching requires separate calibrated evidence.

## L07 — Transition ownership

Keep one logical target and one presented value per animated property, use monotonic time and separate callback identity from semantic completion. In a toolkit-owned surface, sample the active presentation before replacing it. In a compositor-owned transition, use supported host hooks or state that the capability is unavailable; an ordinary Wayland client cannot read arbitrary foreign surface trajectories. Preserve functional outcomes under Reduce Motion, but independently validate the actual host preference policy. [Independent linear model](../26_INTERACTIVE_EXAMPLES/motion_transition.py) is intentionally not calibrated to macOS; duration is a caller-provided fixture input. [Reference fixtures](../22_MEASUREMENTS/motion.md#l07--interruption-fixtures-not-run) remain unexecuted.
