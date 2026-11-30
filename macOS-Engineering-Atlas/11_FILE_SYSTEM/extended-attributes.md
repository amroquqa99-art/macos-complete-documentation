# `fs.extended-attributes` — Extended Attributes

**السلوك الموثّق / Documented behavior.** `FileManager` يوفّر قراءة وكتابة سمات المحتوى. السمات المخصصة ليست جرسة بحث ولا تُعرض افتراضيًا في الواجهة. / FileManager exposes resource values; custom attributes are not automatically searchable or displayed.

**رصد مرجعي / Reference fixture.** أضف سمة اختبارية ثم تحقق من ظهورها في واجهة القراءة فقط، وليست في Finder. / Add a test attribute, confirm it appears only in the reading API and not in Finder search.

**الأدلة / Evidence:** `fs.filemanager`, `fs.hierarchy`. [سجل الأدلة / Registry](../SOURCES.json).
