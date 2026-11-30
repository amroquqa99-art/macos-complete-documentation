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
