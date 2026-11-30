# المهام المتبقية / Remaining tasks

هذه قائمة عمل للأطلس. «سجل أولي» يعني أن للمكوّن صفحة ومصادر أو فجوات محددة؛ لا يعني أنه اجتاز القياس أو مراجعة القبول. العدد المرجعي يأتي من [فهرس المكوّنات](28_COVERAGE_MATRIX/components.csv). / This is the Atlas work list. An initial record is not equivalent to empirical verification or acceptance. The catalog is the source of record for counts.

## التوثيق والمواصفات / Documentation and specifications

- [x] **السجلات الأولية لإدارة النوافذ / Initial window-management records:** تغطية كل المداخل الـ25 المفهرسة لهذا القسم. / Initial coverage of all 25 catalogued records in this section.
- [ ] **تعميق إدارة النوافذ / Deepen window management:** استكمل حالات الانتقال والإتاحة وحقول القالب حيث تنطبق، وطبّق اختبارات البناء المرجعي، خاصة الحركة والتركيز عبر الشاشات والاستعادة. / Fill applicable template and behavior gaps and run the reference fixtures.
- [x] **السجلات الأولية لسطح المكتب / Initial desktop-shell records:** تغطية كل المداخل الـ26 المفهرسة لهذا القسم. / Initial coverage of all 26 catalogued desktop shell entries.
- [ ] **تعميق سطح المكتب / Deepen desktop shell:** استكمل حقول القالب ولقطات المظهر واختبارات الحواف والإتاحة والحركة وطبّق [سيناريوهات سطح المكتب](25_TEST_SCENARIOS/desktop-shell.md). / Complete applicable fields, capture the appearance and run edge, accessibility and motion fixtures.
- [x] **السجلات الأولية للنظام البصري / Initial visual-system records:** كل المداخل الـ33 لها سجل أولي، مع قيم API دلالية وبروتوكول قياس. / All 33 catalogued entries have an initial record with API tokens and a capture protocol.
- [ ] **الحركة وتعميق النظام البصري / Motion and visual-system depth:** اكتب سجلات الحركة والإلغاء والنسخ منخفضة الحركة. نفّذ قياسات المظهر على Mac لاستكمال Design Tokens وحقول القالب، خاصة الحركة والمواد. / Specify motion, interruption and reduced-motion variants; run reference captures to fill measured tokens and applicable record fields.
- [ ] **الإدخال وإمكانية الوصول / Input and accessibility:** وسّع جدول الاختصارات والإيماءات حسب العتاد والسياق، وغطِّ العربية وRTL وVoiceOver وFull Keyboard Access. / Expand fixture-aware shortcuts and gestures; verify Arabic/RTL, VoiceOver and keyboard traversal.
- [ ] **التطبيقات / Native apps:** تبقّى 60 سجلًا بلا مواصفة أولية. طابق قائمة التثبيت النظيف، ثم وسّع السجلات الحالية لـ Finder وSystem Settings وSpotlight لتشمل الشاشات والمسارات الافتراضية والأخطاء. / Specify the 60 remaining records and deepen those already started; reconcile against the clean-install inventory.
- [ ] **المعمارية والملفات والخدمات / Architecture, files and services:** وثّق حدود Darwin وXNU وأطر الواجهة ومسار الإدخال، وAPFS وSpotlight Indexing والنسخ الاحتياطي وخدمات المستخدم. اربط تفاصيل الشيفرة بإصدار منشور قبل نسبتها للبناء المشحون. / Trace documented subsystem boundaries and version-scope any code claims.
- [ ] **العتاد والأمان والصوت والمنظومة / Hardware, security, sound and ecosystem:** وثّق الاعتماد على الجهاز والمنطقة واللغة والحساب، وحالات الرفض والانقطاع والاسترداد وبدائل Linux المشروعة. / Cover feature constraints, denial, disconnect, recovery and independent Linux equivalents.
- [ ] **التاريخ والحالات الطرفية / History and edge cases:** حوّل التسلسل الزمني إلى فروق هندسية على مستوى المكوّنات، وثّق التعارضات، ووسّع حالات انقطاع الشاشة والأخطاء والنوافذ غير المستجيبة. / Turn the timeline into component-level deltas; document conflicts and failure paths.

## أعمال تحتاج بيئة أو أدلة إضافية / Work needing a runtime or additional evidence

- [ ] **Mac مرجعي نظيف / Clean reference Mac:** ثبّت جرد `26B131` قبل تغيير الإعدادات، وسجّل التهيئات والفروق بين الأجهزة والشاشات. / Record clean-install defaults and device/display variants. **العائق / Blocker:** لا بيئة macOS مرجعية متاحة في هذه الجلسة.
- [ ] **التقاط الحركة والقياسات / Capture motion and geometry:** نفّذ [قياس Dock](22_MEASUREMENTS/dock.md) و[حالات النوافذ](25_TEST_SCENARIOS/window-management.md)، مع إطارات معايرة وسجل إدخال وبصمات ملفات. / Run the fixtures with calibrated captures, event logs and digests.
- [ ] **تحقق من تغطية الوسائط / Reconcile media coverage:** اربط الصور والفيديو المرجعي بكل بناء أو ميزته، سجّل النطاق والترخيص، وعالج إصدارات التاريخ التي لا تتوفر لها صورة مثبتة. الفيديوهات الكاملة مرتبطة خارجيًا حاليًا؛ النسخ المحلية تحتاج مصدرًا وإذن توزيع حيث ينطبق. / Map visual evidence to feature/build scope and close missing historical coverage; full videos remain external.
- [ ] **تنفيذ Linux والتحقق / Linux implementation and comparison:** صنّف بقية القدرات حسب المضيف، ثم اختبر نماذج على إصدارات GNOME/KDE/Wayland محددة. حدّث تقارير التطابق بعد المقارنة الفعلية. / Map remaining capabilities, run host-specific prototypes and report comparative results.
- [ ] **مراجعة مستقلة / Independent review:** أكمل مراجعة الأدلة وقابلية التنفيذ واكتشاف التفاصيل الناقصة، وسجّل التصحيحات وإعادة التحقق. اختبار Nemotron متعدد الوسائط ما زال معلقًا. / Complete independent evidence, gap and implementation-readiness review; the requested multimodal model has not been run.

انظر أيضًا [مصفوفة القبول](ACCEPTANCE_MATRIX.md) و[الفجوات المحددة](29_KNOWN_UNKNOWNS/README.md). / See also the acceptance matrix and specific known unknowns.
