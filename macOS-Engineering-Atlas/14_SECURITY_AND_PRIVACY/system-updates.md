# `security.system-updates` — System Updates

**السلوك الموثّق / Documented behavior.** تحديث الإصدار العام وبيانات الحماية التي تُسلّم في الخلفية مساران مختلفان؛ رقم بناء النظام وحده لا يحدد نسخ بيانات الحماية. / OS updates and background security data are separate delivery paths; OS build does not identify all security data versions.

**رصد مرجعي / Reference fixture.** سجّل بناء النظام وبيانات التحديث المتاحة على جهاز اختبار قبل أي تغيير. / Record the build and available update metadata before changing the test system.

**الأدلة / Evidence:** `service.update`, `security.malware-defense`. [سجل الأدلة / Registry](../SOURCES.json).
