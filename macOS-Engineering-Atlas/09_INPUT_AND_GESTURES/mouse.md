# `input.mouse` — Mouse

**السلوك الموثّق / Documented behavior.** يدعم الإعداد سرعة التتبّع واتجاه التمرير والنقر الثانوي وفق القدرات؛ لا تفترض أن كل ماوس يدعم اللمس. / Available options depend on hardware; distinguish plain mouse and Magic Mouse.

**رصد مرجعي / Reference fixture.** قارن ماوس USB وMagic Mouse وسجّل الإعدادات الموجودة والأحداث. / Compare settings and emitted events on two mouse types.

**الأدلة / Evidence:** `input.mouse-settings`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.naturo-limit`: Naturo currently documents Windows 10/11 as its supported primary platform; macOS is coming soon and Linux is a placeholder. Do not select it for this atlas's current native desktop capture workflow.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
