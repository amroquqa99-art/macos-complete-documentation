# `shell.menu-extras` — Status items

**Contract / العقد.** عناصر حالة قد تفتح تفاصيل أو أدوات تحكم. يصف دليل Apple `Command` مع السحب لإعادة ترتيب عناصر الحالة أو إخراجها من الشريط؛ `NSStatusBar` يدير عناصر التطبيقات، ويحذّر من عدم ضمان ظهورها مع المساحة المحدودة. / Status items can expose controls and activity. The guide documents Command-drag; AppKit warns that availability is not guaranteed.

**Boundaries / الحدود.** لا تضمن أن كل عنصر ثابت أو تابع لواجهة `NSStatusBar` العامة. وفّر مدخلًا بديلًا إلى وظيفة التطبيق ولا تجعل غياب العنصر دليلًا على توقف الخدمة. / Do not infer API ownership or service failure from a missing status icon.

**Evidence and acceptance / الدليل والقبول.** `shell.status-items`. `SHELL-02`: اختبر عنصرًا قابلًا للنقل قبل وبعد سحب Command، وعنصر تطبيق تجريبي تحت ضيق المساحة؛ افحص الوصول البديل. / Test reorder and constrained layout with an app-owned fallback. Exact eviction order is unknown.
