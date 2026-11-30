# قياس الحركة / Motion capture protocol

**الحالة / Status:** لا قياسات تشغيل على `26B131`. / No reference run on `26B131`.

1. ثبّت البناء، الجهاز، الإعداد، معدل تحديث العرض، المقياس، وسيلة الإدخال، وطريقة الالتقاط. سجّل مجموعة الضبط ومعرّف الحالة والعينة والطوابع الزمنية الأصلية. / Pin build, hardware, settings, refresh, scale, input and capture method. Keep fixture/run identifiers and original frame times.
2. قبل الإدخال سجّل الوضع المستقر، ثم لحظة الإدخال، وأول إطار يتغير، وكل مرحلة وسيطة، وأول إطار مستقر بعد الحركة. قارن زمن تقديم الإطار بزمن ترميزه؛ إن كانت ساعة الإدخال غير متزامنة، لا تحسب تأخر الإدخال. / Record baseline, trigger, first visible change, intermediate phases and settlement. Distinguish presentation from encoding; don't calculate input latency across unsynchronized clocks.
3. استخدم مجالًا للبداية بين آخر إطار مستقر وأول إطار متغير، ومجالًا للنهاية من آخر إطار متغير إلى أول إطار يستقر ويظل كذلك مدة مراقبة تُذكر في التهيئة. وسّع المجال عند ضياع إطارات. / Bracket onset and end between frames, using a documented observation window for settlement. Widen bounds where frames are missing.
4. سجّل \(x,y\)، والحجم والمحاور، والاستدارة والعتامة، وتغير المرشح أو الظل عند إمكان عزلها. قارن حالة منتهية بحالة معكوسة وحدث إلغاء وسط الحركة حيث ينطبق. لا تستنتج spring أو easing من ناتج لا يعزل النموذج. / Extract position, scale, rotation, opacity and visual filter/shadow response only when separable. Compare completion, reversal and cancellation. Empirical trajectories alone need not identify a unique model.
5. أعد التشغيل مع Reduce Motion، واحتفظ بالنتيجة الدلالية (كانتهاء الفعل أو بقاء التركيز). إن لم يحدث تغير، سجّل المجال الزمني المُراقب بدل تعميم أن الحركة مستحيلة. / Repeat with Reduce Motion and record semantic outcomes. For a no-change result, specify the observation window.

| Field | Units / الوحدة | Recording rule / قاعدة التسجيل |
|---|---|---|
| `input_at`, `first_change`, `settled` | timestamps + uncertainty | سجل الساعات ومجالات الإطار. / Keep clock IDs and frame brackets. |
| `duration`, `delay`, `frame_intervals` | ms | الفواصل المتغايرة لا تُستبدل بـ nominal FPS. / Use real gaps rather than nominal FPS. |
| `position`, `extent`, `scale`, `rotation` | px or pt; ratio; degrees | فرّق بين أبعاد الرصد وقياس العرض المنطقي. / Keep capture and logical coordinates distinct. |
| `opacity`, `blur`, `shadow` | method-defined | خصائص العينة المركبة ليست ثوابت محرك الرسم. / Composite characteristics do not establish renderer internals. |
| `end_state`, `cancel`, `reduce_motion` | categorical | سجّل الحالات وظروف الإدخال حتى من دون حركة ظاهرة. / Preserve outcomes even when nothing animates. |

ثبّت ملف المصدر وبصمته واربط النتيجة بمعرّف `motion.*`. الأعمدة غير المتاحة تبقى `UNKNOWN`. / Bind results to a local source, digest and `motion.*` ID; unavailable observations remain `UNKNOWN`.

## L07 — Interruption fixtures (not run)

Use a named app-owned Core Animation layer fixture and separate shell fixtures. Record input timestamp, animation ID, model target, presentation sample, display frame timestamp and callback flag. Use synthetic scalar or position changes; no personal data.

| ID | Stimulus | Oracle / observation |
|---|---|---|
| MOT-L07-01 | Explicit animation with and without model update | Compare stored and displayed endpoints; log return to stored model separately. |
| MOT-L07-02 | Remove active animation, then repeat while preserving presented value | Compare discontinuity at removal; measure C0 position error; don't infer velocity. |
| MOT-L07-03 | Retarget twice mid-flight | Log old/new IDs, presented position, velocity estimate and completion callbacks. No default C1 tolerance. |
| MOT-L07-04 | Parent/child timing, pause then resume | Log both local clocks; measure elapsed pause and progress before/after. |
| MOT-L07-05 | Remove active animation with delegate and transaction completion installed | Distinguish callback invocation and successful completion. |
| MOT-L07-06 | Change Reduce Motion during owned layer and Dock movement separately | Record preference notification, endpoint and policy; do not assume identical adaptation. |
| MOT-L07-07 | Repeat L07-03 for Dock and window transitions | Capture both directions and frame drop intervals; actual trajectories remain unknown. |

The scalar Python tests establish the independent proposed model only. They cannot validate any of these runtime or fidelity fixtures.
