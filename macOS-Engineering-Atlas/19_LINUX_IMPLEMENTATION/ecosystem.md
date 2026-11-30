# تكافؤ وظائف منظومة Apple على Linux / Linux ecosystem alternatives

هذه خيارات وظيفية `INFERRED`؛ صلاحية الربط بخدمات Apple تحتاج عقدًا معلنًا لا تشابهًا في السلوك. / Functional alternatives do not imply Apple service interoperability.

| Group | Class | Boundary / الحد |
|---|---|---|
| State handoff, file sharing, clipboard | `service` with participating clients | Require explicit target, consent, expiry and cancel. / حدّد الاستلام والموافقة والإلغاء. |
| Additional display or shared input | `compositor` or `service` | Verify where the app runs and where input is delivered; screen streaming, shared input and remote control are separate. / افصل البث عن نقل الإدخال والتحكم. |
| Webcam, scanning, hotspot | `service` with device support | Observe discovery, connection and release. Carrier and accessory restrictions stay separate. / سجّل الاكتشاف والاتصال والتحرير. |
| Apple Account, iCloud, Find My, iPhone Mirroring | `exclusive` for full Apple semantics | A replacement may implement local accounts, sync or device discovery, but does not inherit Apple trust, entitlement or device-control semantics. / البديل الوظيفي لا يرث عقود Apple. |
| Intelligence, writing and screen context | `service`; `exclusive` for Apple-specific PCC/Siri | Separate local execution, explicit external transfer and user-visible controls. Use synthetic inputs in comparisons. / افصل التنفيذ المحلي والإرسال الخارجي وسجّل الأهلية. |
