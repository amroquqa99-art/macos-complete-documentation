# `shell.apple-menu` — Apple menu

**Contract / العقد.** قائمة نظام ثابتة الدور في شريط القوائم، تعرض مداخل System Settings وقفل الشاشة وإيقاف التشغيل، ويمكن فتح تطبيق حديث من Recent Items. / System-owned menu offering Settings, Lock Screen, Shut Down and Recent Items entry points.

**Boundaries / الحدود.** فتح القائمة لا ينفّذ الأمر. لا تخلط هوية مصدر قائمة النظام مع `NSApplication.mainMenu`، ولا تختبر أوامر الإنهاء غير الضرورية لرصد العرض. ترتيب العناصر والاختصارات الديناميكية غير مجرودة. / Menu opening is separate from dispatch. System and app menu ownership differ; order and dynamic shortcuts are not inventoried.

**Evidence and acceptance / الدليل والقبول.** `shell.apple-menu-commands`. `SHELL-01`: افتح القائمة في تطبيقين، وقارن مداخل النظام وافتح Settings كاختبار آمن غير هدّام. / Compare system commands across app switches and open Settings for a non-destructive dispatch check.
