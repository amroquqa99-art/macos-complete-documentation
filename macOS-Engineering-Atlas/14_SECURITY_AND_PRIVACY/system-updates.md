# `security.system-updates` — System Updates

**السلوك الموثّق / Documented behavior.** تُصدر Apple تحديثات إصدار النظام محسوبة على التحسينات والأمان. وتوثّق حماية XProtect أن تواقيع البرمجيات الخبيثة تُحدَّث آليًا وبمعزل عن تحديثات إصدار النظام، وأن التذكير بإلغاء التوثيق يجري في الخلفية. / System-version updates carry improvements and security fixes; XProtect signatures and revocation checks update independently of macOS upgrades.

**استنتاج / Inference.** لا يذكر الدليل صيغة تعريف نسخة بيانات الحماية، ولا يثبت رقم البناء وحده إصدار كل بيانات الحماية؛ لا تعميم بناءً على رقم البناء. / The sources don't define a version identifier for security data, so a build number alone cannot establish which data versions are active.

**رصد مرجعي / Reference fixture.** سجّل بناء النظام وبيانات التحديث المتاحة على جهاز اختبار قبل أي تغيير. / Record the build and available update metadata before changing the test system.

**الأدلة / Evidence:** `service.update`, `security.malware-defense`. [سجل الأدلة / Registry](../SOURCES.json).