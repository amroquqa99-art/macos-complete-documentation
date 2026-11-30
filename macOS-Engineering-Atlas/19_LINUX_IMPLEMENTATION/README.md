# macOS-to-Linux Engineering Translation Layer

التصنيف لكل قدرة لا للتطبيق كله. قدرة مثل عرض الأيقونات قد تُنفّذ محلياً، بينما تنشيط نافذة تطبيق آخر يتطلب تكاملاً مختلفاً. / Assign feasibility per capability: rendering local icons and activating another application's windows have different integration needs.

| Class | العربية / Interpretation |
|---|---|
| `direct` | تنفيذ داخل سطح أو عملية يملكها التطبيق / Implement within an owned surface or process. |
| `extension` | إضافة مدعومة بإصدار محدد / Supported extension for a specified host version. |
| `standalone` | تطبيق مستقل / Standalone application. |
| `shell` | تعديل أو تكامل Desktop Shell / Shell integration or modification. |
| `compositor` | تغيير أو بروتوكول مدعوم من compositor / Compositor feature or change. |
| `service` | خدمة عبر العمليات / Cross-process service. |
| `framework` | عقد مشترك لتطبيقات مشاركة / Shared framework for participating apps. |
| `exclusive` | تبعية لعتاد أو خدمة حصرية / Reliance on exclusive hardware or services. |
| `incomplete` | يتعذّر التطابق الكامل بالقدرات المعروفة / Full equivalence unsupported by known capabilities. |
| `unassessed` | لا يكفي الدليل لتحديد مسار / Evidence is insufficient to choose a path. |

| Component | Candidate / المسار المرشح | Boundaries / الحدود |
|---|---|---|
| `shell.dock` | [Per-feature mapping / خريطة القدرات](dock.md) | مزيج من سطح محلي وتكامل Shell / Local rendering and shell integration. |
| `arch.xnu` | `incomplete` architecturally / معمارياً | Linux supplies its own syscall, scheduling and driver contracts. تطبيق صدفة سطح مكتب لا يقتضي إعادة إنتاج النواة. |
| `app.finder` | `standalone` for local browsing; `service` candidate for index / تصفح محلي وفهرسة مشروطة | GTK or Qt are UI candidates; use stable location identifiers for view changes. Apple device sync and iCloud semantics are `unassessed`. |
| `shell.spotlight` | `standalone` for search UI; `extension` or `shell` for system shortcut / واجهة مستقلة واختصار يقرره المضيف | Provider adapters need cancellation; application search and filesystem search do not imply system-wide clipboard or Siri access. |
| `app.system-settings` | `standalone` pane UI, `service` for managed settings / واجهة وخدمات كتابة | Read actual host capabilities and settings authority; writable device and session controls depend on the selected Linux stack. |

ويغطي [مسار النوافذ وSpaces](window-management.md) دورة الحياة والتصغير وFill وZoom والتبليط وFull Screen وSplit View والمساحات وStage Manager. هذه مرشحات `INFERRED`؛ بقية صفوف الفهرس `unassessed` إلى حين بحثها. / The window-management translation covers those features explicitly; unlisted components remain `unassessed`.

[مسار سطح المكتب / Desktop shell translation](desktop-shell.md) يغطي قوائم التطبيقات والإشعارات والتحكم ومداخل الجلسة. / Covers app menus, notifications, controls and session entry points.

[النظام البصري / Visual system](visual-system.md) يغطي أدوار اللون والمواد والخطوط وهندسة الواجهة. / Covers color roles, materials, typography and geometry.

[الحركة / Motion](motion.md) تغطي مسؤولية التطبيق أو compositor وسياسات الإلغاء وتقليل الحركة. / Covers ownership, cancellation and reduced-motion policy.

[العتاد / Hardware](hardware.md) يحدد مسؤولية الطاقة والعرض والأجهزة والتخزين والموافقات على العتاد. / Assigns power, display, peripherals, storage and device-consent boundaries.

[الأمان والخصوصية / Security and privacy](security-and-privacy.md) يفصل النسخ المحلية عن عقول Apple الحصرية. / Separates locally reproducible controls from Apple-exclusive mechanisms.

[قياسات مضيف مُسمّى / Named-host measurements](host-evidence/fedora-45-gnome-measurements.md) — قياس قراءة فقط على Fedora 45/GNOME/PipeWire، ببصمات. / Read-only measurement on one named Linux host with digests.
