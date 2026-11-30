# خريطة تحويل الإخراج إلى سجل أطلس / Output-to-record mapping

كل مخرج يُترجم إلى حقل سجل، بصنف دليل، وبشرطه. لا يُكتب سجل من إخراج غير مبصوص. / Every output maps to a record field with an evidence class; no record is written from an undigested output.

| مخرج / Output | حقل / Field | سجل / Record | صنف / Class | شرط التحويل / Condition |
|---|---|---|---|---|
| `baseline.txt` → `sw_vers` | `release.build` | `history.golden-gate` | `VERIFIED_EMPIRICAL` | يجب أن يتطابق مع `26B131` أو يُسجَّل البناء الآخر منفصلًا / must match 26B131 or be recorded separately |
| `baseline.txt` → `hw.model`, `machdep.cpu.brand_string` | `variants` | `hw.*` | `VERIFIED_EMPIRICAL` | إن كان المضيف VM تُلصق الملاحظة بـ`host=VM` ولا تصف عتادًا فيزيائيًا / VM hosts are labelled and never describe physical hardware |
| `baseline.txt` → `csrutil status` | `behavior` | `security.sip` | `VERIFIED_EMPIRICAL` | الحالة فقط، بلا تغيير / status only |
| `baseline.txt` → `spctl --status` | `behavior` | `security.gatekeeper` | `VERIFIED_EMPIRICAL` | الحالة فقط / status only |
| `screen-geometry.json` → `frame`, `visibleFrame`, `backingScaleFactor` | `geometry` | `hw.display-scaling`، `hw.retina-rendering` | `VERIFIED_EMPIRICAL` | قيمة لكل شاشة، مفتاحها `displayID`؛ `localizedName` وسمٌ لا مفتاح، وقد يتكرر بين شاشتين متطابقتين / one value per screen keyed by `displayID`; the localized name is a label, not a key |
| `screen-geometry.json` → `safeAreaInsets`, `auxiliary*` | `behavior` | `hw.notch-aware-layout` | `VERIFIED_EMPIRICAL` | لا تُشتق من اسم الطراز / never inferred from model name |
| `screen-geometry.json` → `visibleFrame` مقابل Dock/الشريط | `work area` | `windows.display-work-area` | `VERIFIED_EMPIRICAL` | يُقاس في حالة إعداد واحدة مثبّتة / measured under one fixed setting |
| `audio-devices.json` → قائمة الأجهزة والافتراضي | `behavior` | `hw.audio-devices` | `VERIFIED_EMPIRICAL` | لا يتضمن أي تشغيل أو تحويل / no playback or switching is performed |
| `audio-devices.json` → `nominalSampleRate`, عدد المجاري | `algorithms` | `service.audio-hardware` | `VERIFIED_EMPIRICAL` | صيغة التيار لا تُشتق من الاسم / stream format read, not guessed |
| `defaults-domains.txt` | `preferences` | سجلات `shell.*` و`app.*` المعنية | `VERIFIED_EMPIRICAL` | قراءة فقط؛ ولا تُنسب نطاقات مفقودة إلى «معطّل» / absence is not evidence of disabled |

## قواعد كتابة السجل بعد الالتقاط / Post-capture record rules

1. ألصق `SHA256SUMS` في سجل الأطلس أو أشر إليه ببصمة كاملة. / Attach or cite the digest file.
2. سجّل أداة الالتقاط وإصدارها وتاريخه. / Record tool, version and capture time.
3. إن اختلف الناتج بين تشغيلين، سجّل `CONFLICTING` ولا تختر أحد الأرقاب. / Conflicting runs are labelled `CONFLICTING`, not averaged.
4. القيم التي لم تُلتقط تُكتب `UNKNOWN` بقيمة `null`. / Uncaptured values are `UNKNOWN` with `null`.