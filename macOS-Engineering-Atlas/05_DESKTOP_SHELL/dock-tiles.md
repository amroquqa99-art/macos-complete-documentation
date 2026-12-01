# `shell.dock-tiles` — App and window Dock tiles

**Contract / العقد.** بلاطة التطبيق تعرض أيقونته افتراضيًا؛ بلاطة النافذة تعرض نسخة مصغرة من المحتوى مع شارة أيقونة التطبيق. يسترد العميل البلاطة الموجودة بدل إنشائها مباشرة، ويمكنه استخدام `contentView` و`display()` للرسم. / App and minimized-window tiles have distinct default representations. Clients retrieve the existing tile and can supply custom content.

**Boundaries / الحدود.** افصل هوية نافذة مصغرة عن هوية التطبيق، وراعِ الإعداد الذي يصغّر النافذة إلى أيقونة التطبيق. لا تستنتج قياس البلاطة أو عناصرها من أمثلة API. / Keep window and app identities separate and record Dock’s minimize destination.

**Evidence and acceptance / الدليل والقبول.** `shell.dock-tile-content`, `dock.presentation`, `apple.docktile`. `SHELL-08`: قارن التطبيق الافتراضي ونافذة مصغرة ثم غيّر المحتوى وسجّل التمثيل. / Compare default and custom representations. Geometry and update latency are unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-preferences`: Dock size, magnification, edge position (left/bottom/right), minimize effect, titlebar double-click action, minimize-to-app-icon, auto-hide, launch bounce, running indicators and suggested/recent apps are independent user preferences.
- `g27-21.dock-tile-contract`: App tile defaults to applicationIconImage; app tile can show a short string badge but never a smaller app-icon badge. Window tile defaults to miniaturized window content with app badge. Custom contentView draws the entire tile and requires explicit display() updates.
- `g27-21.dock-badges`: Application Dock tile badgeLabel is a short custom string. Window tile default badge derives from the app Dock icon; custom content view suppresses the app badge and leaves the label overlaid.
- `g27-21.dock-running-recents`: Running-app indicators and suggested/recent apps are independent Dock settings; do not conflate a running indicator with an unread badge or recent-item tile.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
