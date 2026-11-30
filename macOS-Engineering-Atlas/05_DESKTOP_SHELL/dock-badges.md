# `shell.dock-badges` — Dock badges

**Contract / العقد.** بلاطة التطبيق تدعم `badgeLabel` نصيًا قصيرًا. شارة أيقونة التطبيق على بلاطة النافذة تختلف عن هذا النص: المحتوى الافتراضي للنافذة يستخدم شارة الأيقونة ولا يدعم النص المخصص؛ مع محتوى نافذة مخصص، يصف AppKit إظهار النص دون شارة الأيقونة. / App tile text is distinct from the app-icon badge on a minimized window tile; custom window content changes the available representation.

**Boundaries / الحدود.** مؤشر التشغيل من إعداد Dock، وليس ناتجًا عن `badgeLabel`. قواعد الاقتطاع واللغة واللون وطريقة القراءة عبر VoiceOver غير مقاسة. / Treat running indicators and badges as separate state.

**Evidence and acceptance / الدليل والقبول.** `shell.dock-tile-content`, `apple.docktile`, `dock.presentation`. `SHELL-08`: اختبر نصًا ثابتًا قبل الانتقال بين محتوى نافذة افتراضي ومخصص وتحقق من تغيّر كل تمثيل على حدة. / Test text and app-icon badge independently.
