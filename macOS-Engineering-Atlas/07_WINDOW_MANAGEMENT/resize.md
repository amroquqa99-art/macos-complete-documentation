# `window.resize` — Window resizing

**Scope / النطاق:** manual resize and AppKit frame constraints / التحجيم اليدوي وحدود إطار AppKit.

| Aspect | العربية / English |
|---|---|
| Eligibility | `resizable` يسمح بتحجيم المستخدم؛ دليل Apple يذكر سحب الحواف للنوافذ المدعومة. / The style permits user resizing; edge drag is a documented entry point. |
| Constraints | `minSize` و`maxSize` للإطار بما فيه شريط العنوان. Apple تستثني `setFrame(_:display:)` ونسخته ذات `animate` من إنفاذ حدود الإطار الموصوفة؛ لا تعمّم على كل طرق التحجيم. / Frame constraints include the title bar and have documented API exceptions. |
| Edge | افصل الحد الأدنى للمحتوى عن الإطار، واختبر الاقتراب من نافذة مجاورة، والتحجيم عبر شاشة مختلفة المقياس. / Separate frame/content limits and test adjacency and mixed scales. |
| Translation | مرّر القيود مع وحداتها وافصل التحجيم التفاعلي عن ضبط الإطار البرمجي. / Keep interactive constraints separate from programmatic frame assignment. |
| Verification | `WIN-17`: جرّب إطارًا غير قابل للتحجيم، ثم نافذة بحدود ثابتة وطريقة ضبط مستثناة. / Compare style eligibility, frame bounds and an exempt setter. |

**Evidence / الدليل:** `windows.resize-constraints`, `apple.windows.guide`; thresholds and interpolation unmeasured / العتبات والاستيفاء غير مقاسين.

## L06 — Resize policy and live transaction / سياسة التحجيم ومعاملة السحب

Public API contracts, not a measured 26B131 implementation. / عقود واجهة برمجية عامة وليست قياسات للبناء المرجعي.

| Rule | Documented behavior | Evidence |
|---|---|---|
| Frame ratio vs frame increments | Setting either cancels the other. Interactive and programmatic geometry differ. | `windows.l06-ratio`, `windows.l06-increments` |
| Content ratio | Content constraints use the content rectangle, not the title-bar-inclusive frame. Content ratio overrides frame ratio; the documented unset value is (0,0). | `windows.l06-content-ratio` |
| Content increments | Content increments override frame increments. | `windows.l06-content-increments` |
| Delegate decision | Frame min/max are already applied when the resize delegate receives the proposed size. It may return the current size to decline or a different size. Do not claim the documented callback applies to every programmatic setter. | `windows.l06-delegate` |
| Live boundaries | A start callback, end callback and read-only live-resize flag exist, with API availability listed from 10.6. | `windows.l06-live-start`, `windows.l06-live-end`, `windows.l06-live-flag` |

**Unknown:** mixed content-ratio/frame-increments or content-increments/frame-ratio precedence, step origin and rounding, pixel snapping across mixed-DPI outputs, edge magnetism thresholds, callback count/order relative to compositor commits, cancellation and accessibility deltas. Do not extrapolate a total priority order from the two documented pairwise rules.

[Executable independent policy model](../26_INTERACTIVE_EXAMPLES/resize_policy.py) · [Contract tests](../25_TEST_SCENARIOS/test_resize_policy.py) · [Reference fixtures](../25_TEST_SCENARIOS/window-management.md#l06--resize-policy-fixtures).
