# `security.sip` — SIP

**السلوك الموثّق / Documented behavior.** يقيّد SIP تعديل موارد نظام محمية حتى لعمليات root. هذا الحد مستقل عن صلاحية مسؤول الجلسة. / SIP restricts changes to protected resources even for root; administrator status is a separate boundary.

**رصد مرجعي / Reference fixture.** وثّق حالة الحماية بأداة قراءة فقط دون إجراء كتابة إلى مسار نظام. / Capture protection status using read-only inspection.

**الأدلة / Evidence:** `security.system-integrity`. [سجل الأدلة / Registry](../SOURCES.json).
