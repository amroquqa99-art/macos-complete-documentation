# `shell.dock-tiles` — App and window Dock tiles

**Contract / العقد.** بلاطة التطبيق تعرض أيقونته افتراضيًا؛ بلاطة النافذة تعرض نسخة مصغرة من المحتوى مع شارة أيقونة التطبيق. يسترد العميل البلاطة الموجودة بدل إنشائها مباشرة، ويمكنه استخدام `contentView` و`display()` للرسم. / App and minimized-window tiles have distinct default representations. Clients retrieve the existing tile and can supply custom content.

**Boundaries / الحدود.** افصل هوية نافذة مصغرة عن هوية التطبيق، وراعِ الإعداد الذي يصغّر النافذة إلى أيقونة التطبيق. لا تستنتج قياس البلاطة أو عناصرها من أمثلة API. / Keep window and app identities separate and record Dock’s minimize destination.

**Evidence and acceptance / الدليل والقبول.** `shell.dock-tile-content`, `dock.presentation`, `apple.docktile`. `SHELL-08`: قارن التطبيق الافتراضي ونافذة مصغرة ثم غيّر المحتوى وسجّل التمثيل. / Compare default and custom representations. Geometry and update latency are unmeasured.
