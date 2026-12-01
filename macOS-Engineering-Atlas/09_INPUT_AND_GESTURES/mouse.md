# `input.mouse` — Mouse

**السلوك الموثّق / Documented behavior.** يدعم الإعداد سرعة التتبّع واتجاه التمرير والنقر الثانوي وفق القدرات؛ لا تفترض أن كل ماوس يدعم اللمس. / Available options depend on hardware; distinguish plain mouse and Magic Mouse.

**رصد مرجعي / Reference fixture.** قارن ماوس USB وMagic Mouse وسجّل الإعدادات الموجودة والأحداث. / Compare settings and emitted events on two mouse types.

**الأدلة / Evidence:** `input.mouse-settings`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.naturo-limit`: Naturo currently documents Windows 10/11 as its supported primary platform; macOS is coming soon and Linux is a placeholder. Do not select it for this atlas's current native desktop capture workflow.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.notification-center-gestures-stacks`: Open Notification Center by clicking date/time or swiping left with two fingers from the trackpad's right edge; close by clicking desktop/date or swiping right. Notifications group into app stacks with expand/collapse, inline actions and clear.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
