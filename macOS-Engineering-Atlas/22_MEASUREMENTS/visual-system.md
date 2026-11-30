# معايرة الواجهة البصرية / Visual system capture

**الحالة / Status:** planned; no reference capture from `26B131`.

1. ثبّت البناء والجهاز ودقة العرض والمقياس ومعدل التحديث وملف ICC وHDR. احفظ صور PNG أصلية مع البصمة وبيانات التهيئة؛ لا تقس قياسات بكسل من صور معاد تحجيمها. / Record build, hardware, resolution, scale, refresh, ICC profile and HDR. Keep original PNGs, digests and fixture metadata; do not measure resized images.
2. جهّز خلفيات صلبة متعددة وشبكة معلومة وفواصل سوداء وبيضاء بترددات مختلفة. التقط كل خلفية قبل وضع العنصر وبعده بنفس الإطار. / Prepare uniform backgrounds, a calibrated grid and line patterns. Capture each backdrop with and without the surface at unchanged geometry.
3. غيّر عاملًا واحدًا أولًا: `Light/Dark`، ثم `Increase Contrast`، ثم `Reduce Transparency`، ثم اختبر التركيبة التي تحتاجها. افصل `SwiftUI regular/clear` في نموذج تطبيق عن سطوح سطح المكتب وعن منزلق أيقونات Appearance. / Change one setting at a time before testing combinations. Keep SwiftUI variants, system shell surfaces and the app-icon Appearance slider distinct.
4. قِس الحدود على محورين. لخلفية الخطوط، سجّل نقصان تباين النمط حسب التردد؛ للشبكة سجّل الإزاحة الظاهرة بعد المعايرة؛ للظل سجّل توزيع الفارق مقابل الالتقاط الخالي من العنصر. النتائج قياسات مخرجات مركّبة مرتبطة بالتهيئة؛ لا تُفسّر تلقائيًا كـ shader أو قيمة alpha داخلية. / Measure both axes, pattern contrast loss, apparent grid shift and shadow difference. Report composite response, not a presumed internal shader or alpha.
5. للنص، افصل baseline وارتفاع السطر وحدود glyph المرئية، واختبر عربية وإنجليزية ونصًا مختلطًا. لزر التركيز، سجّل `firstResponder` والعنصر المرئي واستجابة إعدادات الإتاحة منفصلة. / Distinguish baseline, line height and glyph bounds. Record semantic and visible keyboard focus separately.

## Acceptance / القبول

القياس الصالح يذكر المكوّن والبناء والعينة والإعداد وطريقة الاستخراج والوحدة وعدم اليقين. إذا لم يمكن عزل المؤثر من العينات يبقى `UNKNOWN`. / A valid result specifies component, build, fixture, settings, extraction method, unit and uncertainty. If the samples do not isolate an effect, keep it `UNKNOWN`.
