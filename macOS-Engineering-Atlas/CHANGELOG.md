# سجل التغييرات / Changelog

## Capture kit and host-evidence corrections

- أُصلح عطل تسلسل JSON في `03-audio-devices.swift` (`JSONSerialization` على مصفوفة هياكل `Encodable` كان سيُسقط البرنامج قبل أي إخراج). أُضيفت بوابة VM حقيقية عبر `kern.hv_vmm_present` بدل عبارة تُرجع `false` دائمًا، وحُرست واجهتا macOS 12.0 داخل `#available`، واستُبدل `sha256sum` بـ`shasum -a 256`، وفُصّلت سلطة البصمة إلى `SHA256SUMS` واحد، وأُضيف مفتاح `displayID` وحجب المعرفات الشخصية. / Fixed a fatal JSON-encoding defect in the audio probe, replaced the always-false VM gate with `kern.hv_vmm_present`, moved macOS 12.0 APIs inside an availability guard, ported digests to `shasum -a 256`, unified digest authority, added `displayID` keying and a PII-redaction rule.
- في قياس المضيف حُذفت قيم لا تدعمها البصمات (`GNOME Shell 51.1`/`Mutter 51.1` كانت إصدار PipeWire مكتوبًا بجوار العميل، و`pipewire-pulse` غير ظاهر، و«ثلاث كاميرات v4l2» كانت عقدة `libcamera`)، وسُجّلت أوامر إعادة الإنتاج كاملة. / Removed values the digests don't support and completed the reproduce list.
- أُزيلت الأعداد المثبّتة يدويًا من `TASKS.md` و`CHECKPOINT.md` و`CHANGELOG.md`؛ عدد الحواف يقرأ من `relations.csv`. / Stopped hardcoding the derived edge count in prose.

## App record depth batch, corrected after review

- نُقلت سجلات Safari وMail وMessages وNotes وCalendar وReminders إلى قالب المكوّن الكامل مع مطالبات جديدة موثّقة. سجّلتُ هذه المطالبات بلا `git checkout` مسرّب؛ أي وصف سابق بأنها «أُعيد تسجيلها» غير صحيح، وقد أُزيل. / Six app records moved to the full component template with new sourced claims. They were newly registered, not restored; the earlier "restored after a stray checkout" wording was wrong and has been removed.
- **تصحيح معرّفات.** كانت المطالبات الجديدة تُسجَّل `app.<موضوع>` بينما تستشهد بها السجلات `app.feature.<موضوع>`. وُحّد النظام على `app.feature.<موضوع>` لكل مطالبات التطبيقات (62 مطالبة قديمة + الجديدة)، وسُجّلت خمس مطالبات كانت مكتوبة في السجلات بلا وجود في السجل (`calendar-description/text-size/badge` و`reminders-description/organize`). / Unified the app claim ID scheme on `app.feature.*` and registered five claims that records cited but the registry lacked.
- **تصحيح نطاق.** أُضيف مصدر صفحة ميزات iCloud لدعم مزامنة Tab Groups في `safari-sync`، ومصدر صفحة التنظيم لدعم نطاق «غير المقروء» في `messages-summaries`، وصُحّح رابط أُعيد توجيهه (301) إلى هدفه. / Added sources for the Tab Groups sync and "unread" scope and fixed a redirected URL.
- **تصحيح فهارس.** استُبدل الفهرسان غير الموجودين («Step 3» و«Steps 1–4») بعناوين حقيقية، وصُحّح تعبير «Add a account from an app». / Replaced two non-existent locators with real headings and fixed a typo.
- **تناظر لغوي.** حُذفت من النصف العربي عبارات لا يحملها النصف الإنجليزي (تلخيص/اقتراح Mail في صف 6–9، Echo في صف 17–19)، وأُضيفت إلى الإنجليزي تحفّظات كان يحملها العربي فقط (عدم استنتاج الأهلية من الإصدار، وعودة السلوك بعد الاستعادة). / Removed Arabic-only assertions and restored English-only hedges so both halves match.
- **حالات بيئية.** أُضيفت خطوات استعادة صريحة لخمسة صفوف، وبوابة أهلية Apple Intelligence لصفّي Notes وMessages، وتصريح بأن حالتي «جهازان موقّعان» و«قبل/بعد ترقية» خارج نطاق مضيف مرجعي واحد. / Added restore steps, an eligibility gate, and out-of-scope notes for two-device and cross-build cases.
- **مساحات المعرّفات.** أُضيفت قاعدة في بروتوكول البحث تميّز معرّف المكوّن (`app.safari`) من معرّف المطالبة (`app.feature.safari`) بعد تشابه البادئات. / Documented the component-vs-claim ID namespaces.


## Review corrections

- فُصل الاستنتاج عن السلوك الموثّق في أربعة سجلات أمان، وعُدّلت فهارس 26 مطالبة إلى عناوين أو نص متحقق منه، وأُضيفت خطوات استعادة لثلاث عشرة حالة رصد، وبوابة أهلية لخمسة سجلات عتاد. / Split inference from documented behavior in four security records, corrected 26 locators to verifiable heading text, added restore steps to 13 fixtures and an eligibility gate to five hardware records.

## Executable fixture set for new sections

- أُضيفت ملفات سيناريوهات للعتاد (28) والصوت (7) والأمان والخصوصية (17) والمنظومة (19) والحالات الطرفية (16)، مشتقة من الرصد المرجعي في كل سجل ومرتبطة به. / Added fixture sets derived from each record's reference observation and linked back to it.

## Evidence relation graph

- أُضيف سجل `relations.csv` يشتق حافةً لكل مرجع دليل في نص السجل بين المكوّنات ومطالبات الأدلة من نص السجلات، مع عقد اختباري يعيد الاشتقاق ويفحص الاتساق. / Added a derived relations file with one edge per evidence reference plus a contract test that re-derives it from the records and enforces consistency.

## Display transition specification

- وُسّع سجل فصل الشاشة وفق قالب المكوّن، وفُصلت معالجة تغيير الطوبولوجيا في جلسة قائمة عن استعادة موضع النافذة بعد إعادة إطلاق التطبيق. أضيف مسار مقارنة لـ Wayland. / Expanded the display-disconnect record, separated live topology changes from relaunch restoration, and added a Wayland comparison path.

## Historical evolution initial coverage

- تسعة سجلات تاريخية تميز الإطلاق والشحن ومسارات توافق التطبيقات، وتغلق مرحلة السجل الأولي للمداخل الـ378. / Nine historical records distinguish announcement, shipping and compatibility paths, completing first-record coverage for 378 catalogued entries.

## Edge-case initial coverage

- 17 سجلًا جديدًا للحالات الطرفية تشمل تعطل التطبيقات وفصل الشاشات والإيماءات المتعارضة وحالات الفراغ والاتصال. / 17 new records cover hangs, display loss, competing gestures, empty states and connectivity.

## Security and privacy initial coverage

- 17 سجلًا للإقلاع والتشفير والثقة بالتطبيقات والخصوصية والاسترداد. تبقى حماية النظام مفعّلة؛ تتغيّر أذونات تطبيق الاختبار مؤقتًا في السيناريوهات المعنية. / 17 records cover boot, encryption, app trust, privacy and recovery. System protections stay enabled; relevant fixtures can temporarily change test-app consent.

## Apple ecosystem initial coverage

- 19 سجلًا أوليًا للتكامل بين الأجهزة والخدمات وأهلية Apple Intelligence، مع فصل البدائل الوظيفية على Linux. / 19 ecosystem records with device/service eligibility and separate Linux alternatives.

## Hardware integration initial coverage

- 28 سجلًا أوليًا للعتاد، من الإقلاع والطاقة إلى العرض والاتصال والأجهزة الطرفية. / 28 initial records for startup, power, display, connectivity and peripherals.

## Sound initial coverage

- سبعة سجلات أولية للمؤثرات ومسارات الصوت والإتاحة، مع خطة مقارنة منفصلة عن إعدادات العرض. / Seven initial sound records with route, effect and accessibility fixtures.

## Native apps initial coverage

- 60 سجلًا جديدًا مع اختبارات قبول مخطط لها، وجرد مرشّح يميّز التطبيقات الموثّقة من التوفر الفعلي على البناء المرجعي. / 60 initial records, planned fixtures and clean-install reconciliation notes.

## Input and accessibility initial coverage

- 22 سجلًا للإدخال و15 للإتاحة والتوطين، ومصفوفة اختصارات وترجمة لنطاق Linux. / 22 input and 15 accessibility/localization records, a shortcut matrix and Linux mappings.

## Motion initial coverage

- 31 سجلًا أوليًا يفصل عقود المدخلات من التوقيت غير المقاس؛ أُضيف بروتوكول للإطارات والإلغاء وترجمة Linux. / 31 initial motion records, a frame and cancellation protocol, and a Linux translation.

## Visual design initial coverage

- 33 سجلًا جديدًا وبروتوكول معايرة وقيم تصميمية تفصل عقود API عن القياسات المعلّقة. / 33 initial records and a capture protocol, with API tokens kept separate from pending measurements.

## Desktop Shell initial coverage

- 21 سجلًا جديدًا، و17 سيناريو تحقق يدويًا، وخريطة ترجمة Linux مستقلة. / Twenty-one new records, 17 manual fixtures and a separate Linux translation map.

## Window-management initial coverage

- 12 سجلًا جديدًا تُكمل التغطية الأولية لمداخل قسم النوافذ، وسجل Mission Control، وعشر حالات تحقق وخيارات ترجمة Linux. / Twelve new records bring window management to full initial catalog coverage, plus a Mission Control record, ten fixtures and Linux translation candidates.

## Window focus and related surfaces

- ستة سجلات لـ Focus وZ-order وSheets وModal Windows وPopovers وFloating Panels، وأربع حالات تحقق يدوية جديدة وقائمة مهام متبقية. / Six related-surface records, four manual verification fixtures and a remaining-task list.

## Window management

- عشرة سجلات لسلوك النوافذ وSpaces، مع نموذج فك Split View وسيناريوهات قبول واختصارات وطبقة ترجمة Linux. / Ten window and Spaces records, with a Split View detach model, acceptance fixtures, shortcut data and Linux translation.

## Initial atlas

- نظام مرجعي وسجل ادعاءات وفهرس اكتشاف مستقل عن درجة التحقق. / Reference baseline, claim registry and discovery catalog.
- سجلات أولية لـ Dock وXNU وFinder وSpotlight وSystem Settings، ومسارات تحقق آلية لنموذج رؤية Dock. / Initial records for Dock, XNU, Finder, Spotlight and System Settings; executable Dock visibility traces.
- طبقة ترجمة Dock إلى Linux وتقارير قبول منفصلة. / Separate Linux Dock translation and acceptance reports.

## File system initial coverage

- 26 سجلًا أوليًا من مصادر Apple لسلوك الملفات والصيانة، مع مصدر لكل ادعاء. / 26 initial filesystem records citing scoped Apple sources.

## System services initial coverage

- 13 سجلًا أوليًا لخدمات النظام من مصادر Apple. / 13 initial system-services records citing scoped Apple sources.

## Architecture initial coverage

- 27 سجلًا أوليًا يوثّق نطاق كل طبقة ومصدره، مع تعليمات صريحة بعدم نسب سلوك غير موثق. / 27 initial architecture records scoped to their sources.
