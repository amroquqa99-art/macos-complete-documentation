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
