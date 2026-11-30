# معايرة الواجهة البصرية / Visual system capture

**الحالة / Status:** planned; no reference capture from `26B131`.

1. ثبّت البناء والجهاز ودقة العرض والمقياس ومعدل التحديث وملف ICC وHDR. احفظ صور PNG أصلية مع البصمة وبيانات التهيئة؛ لا تقس قياسات بكسل من صور معاد تحجيمها. / Record build, hardware, resolution, scale, refresh, ICC profile and HDR. Keep original PNGs, digests and fixture metadata; do not measure resized images.
2. جهّز خلفيات صلبة متعددة وشبكة معلومة وفواصل سوداء وبيضاء بترددات مختلفة. التقط كل خلفية قبل وضع العنصر وبعده بنفس الإطار. / Prepare uniform backgrounds, a calibrated grid and line patterns. Capture each backdrop with and without the surface at unchanged geometry.
3. غيّر عاملًا واحدًا أولًا: `Light/Dark`، ثم `Increase Contrast`، ثم `Reduce Transparency`، ثم اختبر التركيبة التي تحتاجها. افصل `SwiftUI regular/clear` في نموذج تطبيق عن سطوح سطح المكتب وعن منزلق أيقونات Appearance. / Change one setting at a time before testing combinations. Keep SwiftUI variants, system shell surfaces and the app-icon Appearance slider distinct.
4. قِس الحدود على محورين. لخلفية الخطوط، سجّل نقصان تباين النمط حسب التردد؛ للشبكة سجّل الإزاحة الظاهرة بعد المعايرة؛ للظل سجّل توزيع الفارق مقابل الالتقاط الخالي من العنصر. النتائج قياسات مخرجات مركّبة مرتبطة بالتهيئة؛ لا تُفسّر تلقائيًا كـ shader أو قيمة alpha داخلية. / Measure both axes, pattern contrast loss, apparent grid shift and shadow difference. Report composite response, not a presumed internal shader or alpha.
5. للنص، افصل baseline وارتفاع السطر وحدود glyph المرئية، واختبر عربية وإنجليزية ونصًا مختلطًا. لزر التركيز، سجّل `firstResponder` والعنصر المرئي واستجابة إعدادات الإتاحة منفصلة. / Distinguish baseline, line height and glyph bounds. Record semantic and visible keyboard focus separately.

## Acceptance / القبول

القياس الصالح يذكر المكوّن والبناء والعينة والإعداد وطريقة الاستخراج والوحدة وعدم اليقين. إذا لم يمكن عزل المؤثر من العينات يبقى `UNKNOWN`. / A valid result specifies component, build, fixture, settings, extraction method, unit and uncertainty. If the samples do not isolate an effect, keep it `UNKNOWN`.

## L07b — Material fixtures (not run)

Use original lossless captures; retain foreground and backdrop frames separately when the host permits. Each comparison needs named build, app, display, ICC/HDR, scale, backdrop, material variant, geometry, focus, accessibility toggles and timestamps.

| ID | Setup | Oracle or observation |
|---|---|---|
| GLASS-01 | Fixed capsule over calibrated grid, enter and exit | Map apparent displacement versus position and time; no assumed optical coefficient. |
| GLASS-02 | Same control over text and uniform light backdrop | Compare outer shadow response with the unoccluded backdrop; verify qualitative direction, not numeric alpha. |
| GLASS-03 | Small control and large sidebar, bright then dark backdrop, active/inactive window | Log appearance adaptation and focus separately; measure actual thresholds only from samples. |
| GLASS-04 | Clear glass over bright and dark synthetic media, with and without author dimming | Compare readability and composite luminance. The 0.35 overlay is HIG advice, not a reference measurement. |
| GLASS-05 | Two custom views in container; vary spacing, union IDs and insertion/removal | Record merge/split and selection targets; distinguish shape identity from visual proximity. |
| GLASS-06 | AppKit standard visual effect with independent inside/outside patterns; leaf vs parent vibrancy | Identify backdrop domain and foreground inheritance; no Apple shader claim. |
| GLASS-07 | Repeat with all eight combinations of three accessibility settings | Preserve semantic action and compare visual changes; no precedence assumed. |

All seven are unexecuted reference procedures. The Python model below only tests a candidate design policy.
