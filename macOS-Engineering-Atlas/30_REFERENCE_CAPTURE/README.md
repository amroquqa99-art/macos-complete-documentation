# حزمة الالتقاط المرجعي / Reference capture kit

**حالة الوثيقة / Document status:** السكربتات **لم تُشغَّل ولم تُصرَّف بعد**؛ لا يوجد سلسلة أدوات macOS في بيئة إعداد التوثيق (`swiftc` غير متاح). صياغة واجهات AppKit وCore Audio مبنية على التوثيق الرسمي، لكن التشغيل والاختبار على `26B131` مؤجَّل حتى تتوفّر بيئة macOS. / The scripts are unrunit and uncompiled; the documentation host has no macOS toolchain. The API usage follows Apple documentation but has not been executed.

**الغرض / Purpose.** تحويل القياسات المعلّقة في [المهام](../TASKS.md) إلى أدلة `VERIFIED_EMPIRICAL` قابلة للفحص: تشغّل هذه السكربتات على جهاز macOS مرجعي، فتُنتج حزمة ملفات موقّعة ببصمات SHA-256، ثم تُحوَّل إلى سجلات أطلس. / Run these scripts on a reference macOS host to turn pending measurements into verifiable evidence.

**قواعد ثابتة / Standing rules:**

1. **الافتراضي قراءة فقط / Read-only by default.** لا يكتب أي سكربت هنا إعدادًا أو يبدّل حالة. أي تجربة تُغيّر حالة (وضع الأمان، إذن تطبيق، Night Shift) تُنفَّذ داخل VM وتُعيد القيم، وتُعلَّم في الحزمة. / No script changes settings. Stateful experiments run in a VM with a restore step and are marked in the bundle.
2. **لا أسرار / No secrets.** لا تُجمع كلمات مرور ولا بصمات ولا مفاتيح استرداد. سكربتات المفتاح والسلسلة تسجّل الحالة فقط. / No passwords, biometrics or recovery keys are collected; status only.
3. **سجّل البيئة قبل كل شيء / Record the environment first.** كل إخراج يحمل `sw_vers`، `hw.model`، وما إذا كان المضيف VM. نتائج VM **لا** تصف عتادًا فيزيائيًا وتُعلَّم في الأطلس. / Every output carries build, model and VM status; VM results are labelled and never describe physical hardware.
4. **الافتراضي هو 26B131 / Reference is 26B131.** إذا اختلف البناء، سجّله ولا تخلطه مع قياسات 26B131. / Record any differing build separately from 26B131 measurements.
5. **حجب المعرفات الشخصية / Redact personal identifiers.** الحزمة تُرفَق كدليل، و`uname -a` و`defaults read` و`system_profiler` تكشف اسم الجهاز والحساب وأسماء الأجهزة المقترنة. احجبها قبل الإرفاق العام، وأعد إنتاج البصمات بعد الحجب واحتفظ بالأصل خاصًا. / The bundle is attached as evidence and exposes host, account and paired-device names: redact before public attachment, regenerate digests, keep the original private.
6. **سلطة بصمة واحدة / One digest authority.** كل حزمة تحمل `SHA256SUMS` واحدًا فقط يكتبه السكربت المنتِج؛ `04-bundle.sh` يعيد التحقق منه ولا يكتب بصمة منفصلة للمحتويات. / A bundle carries a single `SHA256SUMS` written by the producing script; the bundler re-verifies it and adds only the archive's own digest.

## التشغيل / Running

```bash
cd macOS-Engineering-Atlas/30_REFERENCE_CAPTURE/scripts
./01-baseline.sh          # read-only inventory
swiftc 02-screen-geometry.swift -o 02-screen-geometry && ./02-screen-geometry   # may need Screen Recording permission for some values
swiftc 03-audio-devices.swift -o 03-audio-devices && ./03-audio-devices
./04-bundle.sh            # creates capture-bundle-<timestamp>.tar.gz with SHA-256SUMS
```

## المخرجات المتوقعة / Expected outputs

| ملف / File | يغذّي / Feeds |
|---|---|
| `baseline.txt` | `release.build`، `hw.*`، `security.*`، `service.*` |
| `screen-geometry.json` | `hw.display-scaling`، `hw.retina-rendering`، `hw.notch-aware-layout`، `windows.display-work-area` |
| `audio-devices.json` | `hw.audio-devices`، `sound.settings`، `service.audio-hardware` |
| `SHA256SUMS` (داخل مجلد الالتقاط) | التحقق من كل ملف قبل كتابة أي سجل / verifies every file before a record is written |

أرسل مجلد الحزمة كاملًا (لا تقطع الملفات) إلى جلسة التوثيق؛ تُقرأ البصمات وتُكتب السجلات بمصنّف `VERIFIED_EMPIRICAL`. / Return the whole bundle; digests are read before any record is written.

انظر [خريطة التحويل](MAPPING.md) لربط كل إخراج بحقل أطلس، و[التقاط المشاهدات اليدوية](MANUAL-FIXTURES.md) لما لا تستطيع السكربتات قياسه (الحركة، التركيز، VoiceOver، RTL). / See the mapping for output→field conversion and the manual fixtures for what scripts cannot measure.