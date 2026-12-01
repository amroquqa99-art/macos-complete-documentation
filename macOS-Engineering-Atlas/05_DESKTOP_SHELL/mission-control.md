# `shell.mission-control` — Mission Control

**Scope / النطاق:** macOS 27 guide, overview and display scope / عرض النوافذ ونطاق الشاشة في دليل الإصدار 27.

| Aspect | العربية / English |
|---|---|
| Presentation | نظرة عامة تضع النوافذ في طبقة مرتبة وتعرض Spaces وFull Screen وSplit View كمصغرات في الأعلى. / Overview arranges windows and shows desktops, Full Screen and Split View thumbnails in the Spaces bar. |
| Triggers | `Control-Up Arrow` أو زر Mission Control؛ إيماءات Trackpad وMagic Mouse حسب الإعداد؛ السحب لأعلى وفق إعداد Desktop & Dock. / Keyboard, configured gestures or top-edge window drag. |
| Distinctions | `Control-Down Arrow` يعرض نوافذ التطبيق الحالي ضمن المسار الموثّق؛ Show Desktop مسار مختلف يزيح النوافذ. / Current-app overview and Show Desktop are distinct operations. |
| Secondary display | يذكر الدليل أن الدخول من الشاشة الثانية يعرض نوافذ ومساحات تلك الشاشة فقط. اختبر مع Separate Spaces وسجّل الإعداد ولا تعمّم عبر التهيئات. / The guide scopes secondary-display entry to that display; record Separate Spaces in fixtures. |
| Translation | موفّر compositor أو shell مسؤول عن قائمة النوافذ والمساحات لكل إخراج؛ افصل الرسم عن اختيار النافذة والعرض الخاص بالتطبيق. / Build a shell-owned, output-scoped inventory with distinct overview modes. |
| Verification | `WIN-22`: أنشئ نافذة مميزة بكل إخراج، وادخل من الثاني، وقارن عرض التطبيق فقط وعرض سطح المكتب. / Enter from the second display with distinguishable windows and verify mode/scope. |

**Evidence / الدليل:** `shell.mission-control-entry-scope`, `apple.mission-control`. Layout algorithm, thumbnail geometry and animation remain unknown / خوارزمية الترتيب والقياسات والحركة مجهولة.

## G27-03 — Current experience contracts (partial)

- `g27-03.overview-entry`: Mission Control can be invoked by its key, Control-Up or a three-finger upward trackpad gesture in the introductory guide; configurable device variants remain relevant.

Independent Linux candidate: Separate overview, application-only overview and desktop reveal modes. Freeze a stable inventory for interaction and reconcile closed or moved windows before selection commits. Use compositor-owned window metadata and previews with privacy boundaries; avoid CPU readback each animation frame.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.
