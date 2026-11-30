# بروتوكول البحث / Research protocol

1. عرّف المكوّن بمعرّف ثابت، ثم سجّل ما يتوقّف عليه وما يتأثر به. / Assign a stable ID; identify dependencies and affected components.
2. ثبّت الإصدار والبناء وسياق التهيئة. صف مصادر API العامة والشيفرة المنشورة والمشاهدات كلّاً على حدة. / Pin build and fixture scope. Track public API, published code, and observations separately.
3. سجّل كل ادعاء جوهري بمعرّف ومصدر ومحدد داخل المصدر وتاريخ الوصول. للقياس أضف الأداة والظروف والملف المحلّي وبصمته وهامش الخطأ؛ لا تسجّل قياساً بلا عينة. / Record an ID, source, locator and access date per material claim; for measurements add method, conditions, local artifact, digest and uncertainty.
4. قارن المصادر المتعارضة ولا تستبدل إحداها بصمت. افصل اقتراح Linux عن مواصفة macOS. / Retain conflicting evidence and keep Linux proposals separate from reference specifications.
5. راجع الوحدات بصورة مستقلة، افتح فجوات قابلة للمعالجة، وأعد التحقق بعد الإصلاح. / Obtain independent review, file actionable gaps and reverify corrections.

| Status | المعنى / Meaning |
|---|---|
| `VERIFIED_OFFICIAL` | نص رسمي يثبت الادعاء ضمن نطاقه / Official documentation directly supports the statement in scope. |
| `VERIFIED_EMPIRICAL` | تجربة مباشرة قابلة للتكرار / Reproducible direct experiment. |
| `VERIFIED_SOURCE_CODE` | دليل من موضع محدد في شيفرة مثبتة الإصدار / Implementation evidence in a pinned source location. |
| `MEASURED_VISUAL` | قياس من ملف بصري بمعايرة معروفة / Measurement from calibrated visual evidence. |
| `SUPPORTED_SECONDARY` | مصدر ثانوي يدعمه / Supported by a credible secondary source. |
| `INFERRED` | استنتاج أو نموذج يحتاج تحققاً / Reasoned inference or model awaiting verification. |
| `ESTIMATED` | تقريب بمنهج وحدود موثقة / Approximation with documented method and bounds. |
| `UNKNOWN` | لا دليل يكفي؛ القيم الآلية `null` / Insufficient evidence; machine-readable value is `null`. |
| `CONFLICTING` | الأدلة المتاحة متعارضة / Available evidence disagrees. |

## قاعدة الفهرس / Locator rule

`locator` هو نص يمكن لمدقّق التحقق منه على الصفحة نفسها، وليس وصفًا عامًا. تقبل الصيغ التالية فقط: / A locator is text an auditor can verify on the cited page, not a general description. Only these forms are accepted:

- عنوان فرعي موجود في الصفحة، مكتوبًا كما هو ومعه مستواه بين قوسين، مثل `Notarization (H2)`. / A heading that exists on the page, quoted verbatim with its level in parentheses.
- عنوان الصفحة الرئيسي (H1) إذا لم يكن للصفحة تقسيم داخلي؛ أكتبه مع `(H1)`. / The page's H1 when the page has no internal sub-structure.
- معرّف مرساة أو مسار الصفحة نفسه، مثل `mchl9777ee30`. / An anchor ID or the page's own path/slug.
- عبارة من متن الصفحة (ليست عنوانًا)، مكتوبة كما هي ولاحقتها `(body)` — ولا تُستخدم وحدها أبدًا. / A verbatim body phrase, suffixed `(body)`, never used alone.
- نداء بصري معنون مثل `Important` يُوسم `(callout)` ولا يُعدّ عنوانًا. / A labelled callout such as `Important` is marked `(callout)` and never counted as a heading.

لا تقبل الأوصاف المُعاد صياغتها أو العناوين التي لا يوجد مقابل لها في الصفحة؛ فإن لم يوجد عنوانٌ صالح، استخدم H1 أو المسار مع `(body)`. / Paraphrases and absent headings are rejected; when no heading applies, use the H1 or the page path with `(body)`.

## مساحات المعرّفات / ID namespaces

مساحة معرّفات المكوّنات (`components.csv`) ومساحة معرّفات المطالبات (`SOURCES.json`) مستقلّتان، وقد تتشابه بادئاتهما: `app.safari` مكوّن، و`app.feature.safari` مطالبة. المرجع بين قوسين خلفيتين داخل صف العلاقات أو الحقل 18 يعني مكوّنًا؛ وداخل سطر **الأدلة / Evidence:** يعني مطالبة. عند تعارض النصين، سطر الأدلة هو الحاكم. / The component namespace and the claim namespace are independent and share prefixes: `app.safari` is a component, `app.feature.safari` a claim. A backticked ID in a relations row or field 18 names a component; in an Evidence line it names a claim. The Evidence line governs.
