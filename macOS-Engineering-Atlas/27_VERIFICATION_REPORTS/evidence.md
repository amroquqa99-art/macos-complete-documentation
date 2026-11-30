# Evidence Coverage / تغطية الأدلة

البسط: الادعاءات الجوهرية ذات مصدر داعم ومحدد ونطاق؛ المقام: كل الادعاءات الجوهرية المحصاة في مراجعة السجل والنص. / Count material claims with supporting sources, locators and scope over all material prose and data claims enumerated in review.

قياس فحص 2026-11-30 (بعد دفعات التطبيقات والطباعة): 252 مصدرًا مسجلًا و332 مطالبة. كل السجلات الـ378 تسند إلى مطالبة مسجّلة واحدة على الأقل، وثلاث مطالبات موسومة `SUPPORTED_SECONDARY` (متاحف ونسخ مجتمعية تاريخية) تبقى منفصلة عن مصنّف `VERIFIED_OFFICIAL`. تجاوزت اختبارات العقد هذا الربط آليًا؛ وهو ثابت انسجام لا تحقيق صحة متن النص كله.

غير مُستهلَك / Gaps: بعد الربط، تُشر السجلات إلى 332 من 332 مطالبة وحافة اشتقاقية واحدة لكل مرجع، بلا مطالبة معلّقة. أبقيت ثلاث مطالبات تاريخية بوصف `SUPPORTED_SECONDARY` بدل ترفيعها إلى رسمية. عدد الحواف يقرأ من `relations.csv` لا من هذه الوثيقة. / All 332 claims are cited with one derived edge per reference; the edge count is read from the CSV, not asserted here.

**تصحيح الفهارس / Locator correction (مراجعة مستقلة).** أُعيدت كتابة 26 فهرسًا إلى نص يمكن التحقق منه على الصفحة: عنوان فرعي حقيقي مع مستواه، أو H1 لصفحة غير مقسّمة داخليًا، أو عبارة متَن موسومة `(body)`. لا تُقبل العناوين المعاد صياغتها أو العناوين غير الموجودة. القاعدة موثّقة في [بروتوكول البحث](../01_RESEARCH_PROTOCOL.md). / 26 locators were rewritten to verifiable text: a real heading with its level, an H1 for undivided pages, or a verbatim body phrase; paraphrases are rejected.

**فصل الاستنتاج عن الموثّق / Inference split.** في `secure-boot` و`system-updates` و`authentication-dialogs` و`notarization` نُقلت الجمل غير المدعومة مباشرة إلى سطر `استنتاج / Inference` أو `توصية تنفيذية / Implementation requirement`، بدل ورودها ضمن السلوك الموثّق. / Unsupported sentences moved out of the documented-behavior line into a separate inference or implementation-requirement line.

**استعادة الحالة في السيناريوهات / Fixture restore.** أُضيفت خطوة استعادة صريحة لثلاث عشرة حالة في العتاد والحالات الطرفية، بعد أن رصدت المراجعة تغييرات مستمرة (إذن الميكروفون، الوضع، True Tone، Night Shift، Zoom، Reduce Motion) بلا إعادة. / Restore steps were added after review flagged persistent state changes without restore.

**بوابة أهلية العتاد / Hardware eligibility gate.** خمسة سجلات تسجّل `UNKNOWN` عند غياب القدرة على المضيف بدل الاستنتاج أو التقدير. / Five records now record `UNKNOWN` when the host lacks the capability instead of inferring or estimating.

لم يكتمل جرد ادعاءات النص بصورة مستقلة؛ لا نسبة شاملة. / An independent prose-claim inventory is pending; no overall percentage is stated.
