# `arch.xnu` — XNU

| # | Field | العربية / English |
|---:|---|---|
| 1 | ID | `arch.xnu` |
| 2 | Name | XNU — X is Not Unix. |
| 3 | Purpose | نواة هجينة ضمن Darwin. / Darwin's hybrid kernel (`xnu.subsystems`). |
| 4 | Location | طبقة النواة، تحت خدمات مساحة المستخدم. / Kernel layer below user-space services. |
| 5 | History | تجمع مكوّنات Mach وFreeBSD وواجهة IOKit. / Combines Mach, FreeBSD components and IOKit; lineage dates are outside this record. |
| 6 | Appearance | لا واجهة مرئية للنواة نفسها. / No kernel UI surface. |
| 7 | Geometry | غير منطبق؛ الأحجام الثنائية تحتاج إلى عينة إصدار. / UI geometry not applicable; binary sizes require a release specimen. |
| 8 | Materials | غير منطبق / Not applicable. |
| 9 | Layers | `osfmk` لأنظمة Mach و`bsd` لأنظمة BSD؛ `pexpert` لشيفرة المنصة. / Repository boundaries, not a UI stack (`xnu.subsystems`). |
| 10 | States | لا آلة حالات جامعة؛ حالات المهام والخيوط مستقلة. / No single aggregate state machine; task/thread lifecycle requires its own record. |
| 11 | Triggers | مقاطعات المنصة وطلبات واجهة النظام من مساحة المستخدم؛ المسارات الدقيقة تحتاج إلى تتبع. / Platform interrupts and syscall entry are separate research paths. |
| 12 | Transitions | غير مكتملة؛ يلزم ربط إصدار الشيفرة بالمكوّن قبل تحديد قواعده. / A revision-specific subsystem trace remains open. |
| 13 | Input | يحدد `libsyscall` سطح المكتبة الموجه لمساحة المستخدم؛ لا يُستدلّ منه وحده على مسار HID. / `libsyscall` is the user-space library interface; it does not establish the HID route. |
| 14 | Output | عقود الإرجاع وسلوك الأخطاء لكل واجهة تُوثّق مستقلة. / Return contracts and errors belong to each interface. |
| 15 | Motion | غير منطبق / Not applicable. |
| 16 | Sound | غير منطبق / Not applicable. |
| 17 | Dependencies | يضم المصدر `config` و`pexpert` و`libsa` لحدود التهيئة والمنصة والبدء. / The source tree exposes configuration, platform and bootstrap areas. |
| 18 | Relations | `arch.darwin` ⊃ XNU؛ `arch.mach`, `arch.bsd`, `arch.i-o-kit` حدود بحث. / Darwin contains XNU; Mach, BSD and I/O Kit are distinct research boundaries. |
| 19 | Public API | يميّز وصف المصدر واجهة `libsyscall` عن `libkern`؛ رموز ABI الفعلية لم تُجرد هنا. / The tree distinguishes `libsyscall` from `libkern`; ABI symbols are pending. |
| 20 | Edge cases | افصل panic وتعطل برنامج المستخدم وإخفاق بدء التشغيل في إجراءات مستقلة. / Separate panic, user-process failure and boot failure in future test fixtures. |
| 21 | Preferences | إعدادات بناء المصدر ليست تفضيلات System Settings. / Source build configurations are not end-user preferences. |
| 22 | Accessibility | لا سطح UI مباشر؛ أثر أزمنة الإدخال خارج هذا السجل. / No direct UI surface; input latency is separate. |
| 23 | Variants | المصدر يذكر `x86_64` و`ARM64`؛ توافق Golden Gate العام يخص Apple silicon (`release.compatibility`). / Source architecture support and shipping compatibility have separate scopes. |
| 24 | Implementation | بيّن أي عقود مستخدم يحتاجها مشروع سطح المكتب أولاً. / Determine which user-space contracts the desktop actually needs; preserve the selected kernel's native interfaces. |
| 25 | Algorithms | لا خوارزمية جدولة أو VM منسوبة إلى `26B131` من README. / No `26B131` scheduling or VM algorithm is derived from README. |
| 26 | Evidence | [README المثبّت / Pinned README](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/README.md). |
| 27 | Verification | قارن الأقسام والمسارات بـ README المثبّت، واربط نتائج التشغيل ببناء موثوق عند توفره. / Check the cited tree descriptions at the pinned revision; verify runtime claims on a separately identified build. |
| 28 | Acceptance | كل ادعاء عن المنتج المشحون يحتاج إلى ربط الإصدار أو ملاحظة تشغيل. / Shipping-kernel claims require a release mapping or an observation. |
| 29 | Sources | `arch.xnu-osfmk`, `arch.libsyscall`, `apple.xnu`, `apple.compatibility` in [registry](../SOURCES.json). |
| 30 | Confidence | `VERIFIED_OFFICIAL` لوصف الشجرة؛ `UNKNOWN` لتطابق المصدر مع بناء النظام. / Official descriptions for the published tree; build mapping unknown. |
| 31 | Unknowns | ربط المصدر بالبناء، مسار HID حتى خادم النوافذ، وآليات جدولة GPU. / Build mapping, full HID-to-window-server path, and GPU scheduling. |
| 32 | Limitations | README لا يثبت مسار تنفيذ بعينه. / README documents structure; it does not establish an execution trace. |

```mermaid
flowchart TD
    Darwin --> XNU
    XNU --> osfmk["osfmk: Mach subsystems"]
    XNU --> bsd["bsd: BSD subsystems"]
    XNU --> libkern["libkern: C++ IOKit support"]
    XNU --> pexpert["pexpert: platform code"]
    XNU --> libsyscall["libsyscall: user-space syscall library interface"]
```

الأسهم تمثّل تنظيم مستودع المصدر. / Arrows represent source-tree containment.
