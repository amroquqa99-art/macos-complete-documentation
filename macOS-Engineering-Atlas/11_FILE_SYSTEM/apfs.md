# `fs.apfs` — APFS

**السلوك الموثّق / Documented behavior.** Disk Utility يعرض صيغًا مثل APFS لتهيئة الأقراص؛ Time Machine يفضّل APFS. هذا لا يحكي عن design قراءة/كتابة volumes. / Disk Utility offers formats like APFS and Time Machine prefers it; this says nothing about I/O internals.

**رصد مرجعي / Reference fixture.** تحقّق من إدراج الصيغة المستهدفة في واجهة الجهاز قبل أي كتابة، وسجّل نوع الجهاز والصيغة المختارة. / Verify the intended format is offered before writing. / Verify the intended format is listed for the device before any write; record device type and chosen format.

**الأدلة / Evidence:** `fs.timemachine`, `fs.apfs`, `fs.external`. [سجل الأدلة / Registry](../SOURCES.json).
