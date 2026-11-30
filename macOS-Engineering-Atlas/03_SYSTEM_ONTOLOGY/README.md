# شجرة المكونات / Component ontology

الشجرة الحالية في [components.csv](../28_COVERAGE_MATRIX/components.csv): `section` نطاق البحث، و`id` هوية مستقرة، و`name` تسمية البحث. حالة `discovered` تسجّل نطاق العمل ولا تثبت وجود العنصر في بناء معيّن. حالة `specified` تعني وجود سجل أولي يمكن مراجعته، ويحدد السجل حدوده.

The [CSV](../28_COVERAGE_MATRIX/components.csv) records section, stable ID and searchable name. `discovered` represents research scope, with no claim of availability on a given build. `specified` identifies an initial auditable record with its own scope.

استخدم [قالب 32 خانة](component-template.yaml) للسجلات الجديدة. / Use the [32-field template](component-template.yaml) for new records.

علاقات النطاق الحالية: `arch.darwin` يحتوي `arch.xnu`؛ `shell.dock` يتأثر بـ `shell.spaces` ويتلقى وجهة `window.minimize`؛ `app.system-settings` يضم عناصر ضبط Dock. / Current relations: Darwin contains XNU; Spaces conditions Dock availability; Dock is a minimize destination; System Settings exposes Dock controls.
