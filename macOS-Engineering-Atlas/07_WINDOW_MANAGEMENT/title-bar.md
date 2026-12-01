# `window.title-bar` — Title bar

**Scope / النطاق:** AppKit visibility and configurable desktop actions / إظهار العنوان وإجراءات سطح المكتب القابلة للتخصيص.

| Aspect | العربية / English |
|---|---|
| Appearance | `titleVisibility` افتراضيًا `visible` في AppKit؛ Sheet لا تعرض عنوانًا مهما كان الإعداد. / AppKit defaults to `visible`; a sheet never displays its title. |
| Input | إجراء النقر المزدوج قابل للاختيار: Fill أو Zoom أو Minimize أو No Action. سحب شريط العنوان مدخل نقل للنوافذ القابلة للنقل. / Double-click is configurable; dragging the bar can move eligible windows. |
| Edge | إخفاء النص لا يثبت غياب عناصر التحكم أو زوال ملكية التركيز. مناطق السحب عند دمج Toolbar غير مقاسة. / Do not infer control presence or key eligibility from title text alone. |
| Translation | نمذج حالة العنوان وإجراء النقر وحدود السحب كخصائص مستقلة. / Separate text visibility, action mapping and drag hit region. |
| Verification | `WIN-15`: بدّل الإجراءات الأربعة على نفس نافذة الاختبار وقارن إطارها وحالتها؛ اعرض Sheet بعنوان مضبوط. / Compare all four actions and verify a configured sheet title remains hidden. |

**Evidence / الدليل:** `windows.title-visibility`, `windows.title-bar-actions`, `apple.windows.guide`.

## G27-02 — Current shell behavior (partial)

- `g27-02.double-click`: A reported 27.0.1 configuration offers Fill, Zoom, Minimize and No Action as distinct title-bar double-click choices.
- `g27-02.minimize-destination`: The same walkthrough reports a separate preference controlling whether minimized windows go to their application icon or a separate Dock area.

Candidate Linux contract: Dispatch one configured action only; Fill, Zoom and fullscreen are independent, minimize destination is separate. Defer actual frame calculation to the compositor and preserve previous geometry.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.naturo-limit`: Naturo currently documents Windows 10/11 as its supported primary platform; macOS is coming soon and Linux is a placeholder. Do not select it for this atlas's current native desktop capture workflow.
- `g27-18.web-scanner-limit`: Visual Regression Scanner captures Playwright-rendered web pages from sitemaps and performs pixel diffs; it is not a native macOS or GNOME desktop screenshot harness.
- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
