# معمارية macOS: من الإقلاع إلى عرض النافذة

مرجع Golden Gate 27.2.1. يصف هذا الفصل الطبقات العامة ويحلل بنية شجرة XNU المنشورة. وجود ملف في المصدر المفتوح لا يثبت أن تكوينه أو مساره مستخدم في كل جهاز أو بناء تجاري. لمعرفة ما يعمل فعلاً، اربط الملاحظة برقم بناء الجهاز ونسخة المصدر المطابقة إن نُشرت.

## طبقات النظام

| الطبقة | دورها | نقطة التحقق |
|---|---|---|
| Boot ROM وiBoot وسياسة الإقلاع | تتحقق مراحل الإقلاع من المكونات التالية. على Apple silicon ترتبط خيارات الأمان بالنظام المثبت عبر LocalPolicy. يبدأ النظام العادي من لقطة نظام موقعة. | [دليل أمان Apple](https://support.apple.com/guide/security/welcome/web) |
| XNU | نواة Darwin الهجينة. تحتوي شجرة `osfmk/` على مكونات Mach، مثل المهام والخيوط والذاكرة الافتراضية وIPC؛ وتحتوي `bsd/` على جانب BSD، مثل العمليات وواجهات POSIX والملفات والشبكة. | [شجرة XNU ودليلها](https://github.com/apple-oss-distributions/xnu) |
| برامج التشغيل | يوفّر IOKit نموذجاً لبرامج التشغيل داخل النواة؛ يتيح DriverKit فئات مدعومة من برامج التشغيل في فضاء المستخدم. وجود DriverKit لا يعني أنه يغطي كل عتاد أو أن جميع برامج التشغيل أصبحت خارجة عن النواة. | [DriverKit](https://developer.apple.com/documentation/driverkit) |
| فضاء المستخدم | يدير `launchd` خدمات النظام وخدمات جلسات المستخدم. تعمل LaunchDaemons في نطاق النظام ويمكن أن تعمل دون جلسة رسومية؛ تعمل LaunchAgents في نطاق المستخدم المناسب وقد تبدأ عند الطلب. ينقل XPC رسائل بين عمليات منفصلة على مستوى API أعلى من منافذ Mach. | [دليل خدمات launchd](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)، [XPC](https://developer.apple.com/documentation/xpc) |
| تشغيل التطبيقات | تحتوي حزمة `.app` عادةً على `Contents/Info.plist` و`Contents/MacOS` وموارد. يحدد Launch Services التطبيق المناسب للملف أو الرابط، ويحمّل `dyld` المكتبات اللازمة للعملية. يوفّر Universal Binary شرائح لمعمارية المعالج، بينما تترجم Rosetta تطبيقات Intel المدعومة عند توفرها؛ دعم التطبيق يختلف عن دعم إقلاع النظام على Intel. | [Launch Services](https://developer.apple.com/documentation/coreservices/launch_services)، [dyld](https://github.com/apple-oss-distributions/dyld)، [Rosetta](https://support.apple.com/en-us/102527) |
| الواجهة والتركيب | يستقبل التطبيق أحداث التفاعل عبر أدوات مثل AppKit، ويصف نافذته ومحتواها. يوفّر Core Animation طبقات للرسوم والحركة، ويجمع WindowServer أسطح النوافذ ليكوّن المشهد المعروض. Metal واجهة GPU عامة؛ لا تكشف تلك الواجهات خوارزمية المزج الداخلية لكل إصدار. | [AppKit](https://developer.apple.com/documentation/appkit)، [Core Animation](https://developer.apple.com/documentation/quartzcore)، [Metal](https://developer.apple.com/metal/) |

### مثال: فتح مستند وتحديث واجهته

يفتح المستخدم مستنداً من Finder. يختار النظام التطبيق المسجّل لنوع الملف، ويشغّله أو يرسل طلب الفتح إلى العملية القائمة. يقرأ التطبيق الملف عبر نظام الملفات وفق صلاحياته ويفسّر بياناته ويرسم النتيجة في نافذة. يتعامل نظام النوافذ مع التركيب وترتيب النوافذ ومخرجات العرض. لذلك يتوزع التأخير بين الوصول إلى الملف وتشغيل التطبيق ورسم المحتوى وتركيب الإطار؛ سرعة مرحلة واحدة لا تحدد سرعة العملية كلها.

## الذاكرة والتخزين

- **الذاكرة الموحدة:** يشترك CPU وGPU في حوض ذاكرة فعلي في Apple silicon. يظل لكل عملية فضاء عناوين افتراضي وتظل قواعد مزامنة موارد GPU قائمة. مؤشرات ضغط الذاكرة والضغط (compression) و`swap` مفيدة معاً: ارتفاع الذاكرة المستخدمة وحده قد يشمل ذاكرة مؤقتة قابلة للاسترداد.
- **APFS:** يمكن أن تتشارك وحدات تخزين الحاوية مساحتها الحرة. يحتفظ الـ snapshot بمنظر وحدة تخزين عند نقطة زمنية؛ أما clone فهو نسخة ملف أو دليل تتشارك في البداية كتل البيانات وتنفصل عند الكتابة. اللقطة على القرص نفسه لا تحل محل نسخة احتياطية مستقلة.
- **System وData:** يربط النظام وحدتي التخزين المنظمة ضمن مجموعة إقلاع. تمنح SSV سلامة تشفيرية لمحتوى النظام؛ يحمي FileVault سرية البيانات في حالة السكون، وله دور مستقل عن سلامة ملفات النظام.

المصادر: [مراقبة الذاكرة](https://support.apple.com/guide/activity-monitor/view-memory-usage-actmntr1004/mac)، [صيغ الأقراص وAPFS](https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac)، [مرجع APFS](https://developer.apple.com/support/downloads/Apple-File-System-Reference.pdf)، [Signed System Volume](https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web).

## الشبكة والصوت والوسائط

| الواجهة العامة | ما تقدمه | ما يجب قياسه أو توثيقه على حدة |
|---|---|---|
| [Network.framework](https://developer.apple.com/documentation/network) وBSD sockets | اتصالات TCP/UDP وواجهات أعلى لتكوين الاتصال ومراقبته؛ Bonjour لاكتشاف الخدمات المحلية. | دعم IPv4 وIPv6، تغيّر الشبكة، زمن الاتصال ونقل البيانات كل على حدة. |
| [Network Extension](https://developer.apple.com/documentation/networkextension) | نقاط امتداد موثقة مثل VPN وفلاتر الشبكة بحسب نوع الامتداد والصلاحيات. | موافقة المستخدم والإدارة وإصدار SDK؛ ليس بديلاً عن تطبيق الشبكة العادي. |
| [Core Bluetooth](https://developer.apple.com/documentation/corebluetooth) | واجهات Bluetooth Low Energy للتطبيقات. | AirDrop وAirPlay ميزات نظام بأدوار مختلفة، ولا يمكن استنتاج بروتوكولهما الكامل من هذه الواجهة. يقاس الاكتشاف وزمن النقل كل على حدة. |
| [Core Audio](https://developer.apple.com/documentation/coreaudio) و[AVFoundation](https://developer.apple.com/av-foundation/) | أجهزة الصوت ومساراته؛ الالتقاط والتشغيل والوسائط. | افصل معدل العينة وحجم المخزن المؤقت عن زمن التأخير الفعلي، وسجل نوع جهاز الصوت والترميز. |

## جرد قابل للتكرار

على Mac مخصص للقياس: `sw_vers` لإصدار المنتج والبناء، `uname -r` لإصدار Darwin، `vm_stat` لحالة صفحات الذاكرة، `diskutil apfs list` لبنية حاويات APFS، و`system_profiler SPDisplaysDataType` لخصائص العرض. هذه خطوات قراءة؛ لم تُشغّل من بيئة Linux التي أُعد فيها هذا الفصل. عند مشاركة المخرجات، احذف معرّفات الأقراص والأجهزة وأسماء الوحدات الشخصية. دوّن ما لا يظهر عبر الواجهات العامة على أنه غير محسوم إلى أن يوجد دليل مستقل.
