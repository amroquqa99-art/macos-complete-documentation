# `app.finder` — Finder

النطاق: التصفّح والمعاينة وSmart Folders وفق دليل macOS 27. / Scope: browsing, previews and Smart Folders as documented for macOS 27.

| Fields | العربية / English |
|---|---|
| 1–4: identity, purpose, location | `app.finder`؛ Finder؛ إدارة المواقع والملفات من تطبيق يُفتح من Dock. / Finder manages file locations and opens from the Dock. |
| 5: history | لا مقارنة إصدار في هذا السجل. / Historical deltas pending. |
| 6–9: visual, geometry, material, layering | شريط جانبي ومبدّل عرض في شريط الأدوات ومنطقة محتوى. Gallery يعرض معاينة وشريط عناصر أسفلها. الأبعاد والمواد والتركيب `UNKNOWN`. / Sidebar, toolbar view switch and content area; Gallery shows a preview above a filmstrip. Geometry, material and compositing are unknown. |
| 10–12: states, triggers, transitions | `Icon`, `List`, `Column`, `Gallery` تعرض الموقع نفسه بأساليب مختلفة. النقر على وجهة جانبية يغيّر الموقع؛ زر العرض يغيّر تمثيله. أثر تبديل العرض على التحديد والتركيز والتمرير ينتظر الرصد. / Sidebar selection navigates; view control changes presentation. Selection, focus and scroll preservation remain unverified. |
| 13–14: input, output | `Shift-Command-N` ينشئ مجلداً؛ `View > Show Preview` يعاين الملف المحدّد دون فتحه. `File > New Smart Folder` ثم `+` لضبط المطابقة؛ لا تُنقل الملفات (`finder.views`, `finder.smart-folders`). / New Folder shortcut, preview without open, and query-based Smart Folder creation without moving files. |
| 15–16: motion, sound | انتقال الأعمدة وGallery وأصوات العمليات `UNKNOWN` لهذا البناء. / Column/Gallery transition timings and operation sounds unknown. |
| 17–18: dependencies, relations | `fs.file-previews`, `fs.tags`, `shell.spotlight`, `fs.icloud-drive`, `shell.dock`. مرشّح Smart Folder يعرض النتائج؛ لا يُفترض استخدام آلية فهرسة بعينها من دليل المستخدم. / Smart Folders show matches; the guide alone does not establish an indexing implementation. |
| 19: public APIs | لا استنتاج لواجهات Finder الداخلية. / No private Finder API inferred. |
| 20: edge cases | اختبر ملف معاينة غير مدعوم، إزالة وسيط خارجي أثناء عرضه، وملف يحمل وسمين؛ سلوك الأخطاء غير مرصود. / Test unsupported preview, unplugged volume and a doubly tagged file; errors unobserved. |
| 21–23: preferences, accessibility, variants | `Finder > Settings > Sidebar` يضبط الشريط؛ تحقّق من ترتيب VoiceOver وRTL لكل نمط. قارن التخزين المحلي بـ iCloud Drive دون افتراض عمله خارج الاتصال. / Sidebar preferences are documented; VoiceOver, RTL, and offline cloud behavior need fixtures. |
| 24–25: implementation | افصل موفّر المواقع وواجهة العرض ومحرّك الاستعلام. احفظ قواعد Smart Folder كمواصفة استعلام وافصلها عن عمليات نقل الملفات؛ هذا تصميم مرشح. / Separate location, view and query state. Store Smart Folder criteria separately from file mutation; candidate design. |
| 26–29: evidence, tests, acceptance, sources | `apple.finder.guide`. اختبر عرض مجلد ثابت عبر الأنماط الأربعة، معاينة ملف دون فتح تطبيق، وإضافة ثم إزالة وسم مع مطابقة Smart Folder. تحقّق من ثبات موقع الملف ومحتواه. / Check four views, preview without launch, then add/remove a matching tag; assert original file path and content persist. |
| 30–32: confidence, unknowns, limits | `VERIFIED_OFFICIAL` لمسارات الدليل؛ قياسات وبنية داخلية وجرد كامل للشاشات والاختصارات غير متاحة لهذه الدورة. / Official for cited behavior; measurements, internals and exhaustive screens/shortcuts are pending. |
