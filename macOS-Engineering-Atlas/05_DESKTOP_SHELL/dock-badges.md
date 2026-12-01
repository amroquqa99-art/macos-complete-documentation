# `shell.dock-badges` — Dock badges

**Contract / العقد.** بلاطة التطبيق تدعم `badgeLabel` نصيًا قصيرًا. شارة أيقونة التطبيق على بلاطة النافذة تختلف عن هذا النص: المحتوى الافتراضي للنافذة يستخدم شارة الأيقونة ولا يدعم النص المخصص؛ مع محتوى نافذة مخصص، يصف AppKit إظهار النص دون شارة الأيقونة. / App tile text is distinct from the app-icon badge on a minimized window tile; custom window content changes the available representation.

**Boundaries / الحدود.** مؤشر التشغيل من إعداد Dock، وليس ناتجًا عن `badgeLabel`. قواعد الاقتطاع واللغة واللون وطريقة القراءة عبر VoiceOver غير مقاسة. / Treat running indicators and badges as separate state.

**Evidence and acceptance / الدليل والقبول.** `shell.dock-tile-content`, `apple.docktile`, `dock.presentation`. `SHELL-08`: اختبر نصًا ثابتًا قبل الانتقال بين محتوى نافذة افتراضي ومخصص وتحقق من تغيّر كل تمثيل على حدة. / Test text and app-icon badge independently.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-badges`: Application Dock tile badgeLabel is a short custom string. Window tile default badge derives from the app Dock icon; custom content view suppresses the app badge and leaves the label overlaid.
- `g27-21.dock-running-recents`: Running-app indicators and suggested/recent apps are independent Dock settings; do not conflate a running indicator with an unread badge or recent-item tile.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
