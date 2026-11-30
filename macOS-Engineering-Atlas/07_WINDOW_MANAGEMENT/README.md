# إدارة النوافذ / Window management

افصل حالة التطبيق عن حالة النافذة، وعن موضعها الهندسي وعضويتها في Space. انطلاقًا من دليل macOS 27، يوضح هذا الفهرس الفروق التي تغيّر بنية التنفيذ. / Track app lifetime, window lifetime, geometry and Space membership separately. These distinctions matter when implementing a desktop shell.

| Action / الإجراء | Changes / ما يتغيّر | Reference / المرجع |
|---|---|---|
| Minimize / تصغير | تبقى النافذة موجودة وتُمثّل في Dock وفق الإعداد. / Window remains and is represented in the Dock according to settings. | [Minimize](minimize.md) |
| Close or Quit / إغلاق أو إنهاء | الإغلاق يُطلب للنافذة؛ الإنهاء يُطلب للتطبيق وقد يحدث أيضًا وفق سياسة آخر نافذة. / Close addresses a window; Quit addresses the app, which may also terminate under its last-window policy. | [Lifecycle](lifecycle.md) · [Close vs Quit](../18_EDGE_CASES/close-vs-quit.md) |
| Fill / ملء | توسيع الإطار في مساحة سطح المكتب. / Expand in the desktop work area. | [Fill](fill.md) |
| Zoom / ضبط إلى الحجم القياسي | التبديل بين إطار قياسي وإطار المستخدم في AppKit. / Switch between AppKit standard and user frames. | [Zoom](zoom.md) |
| Desktop Tiling / تبليط سطح المكتب | ترتيب إطار أو أكثر في سطح المكتب. / Arrange one or more frames on the desktop. | [Tiling](tiling.md) |
| Full Screen / ملء الشاشة | نافذة مدعومة في Space بملء الشاشة. / Supported window in a full-screen Space. | [Full Screen](full-screen.md) |
| Split View / العرض المنقسم | نافذتان مدعومتان في Space مشتركة مستقلة. / Two supported windows in a shared dedicated Space. | [Split View](split-view.md) |
| Desktop organization / تنظيم سطح المكتب | العضوية والتبديل في Spaces تختلف عن تجميع النوافذ في Stage Manager. / Space membership and switching differ from Stage Manager grouping. | [Spaces](../05_DESKTOP_SHELL/spaces.md) · [Stage Manager](../05_DESKTOP_SHELL/stage-manager.md) |

لا يُستدل من تغيير مساحة عرض النافذة على إنهاء التطبيق أو إنشاء نافذة جديدة. / A change in window placement alone does not establish termination or creation of a window.

## التركيز والنوافذ التابعة / Focus and related surfaces

- [Focus](focus.md) و[Z-order](z-order.md): تقديم إطار داخل مستوى لا يغيّر نافذة `key` أو `main`. / Raising a frame within its level does not itself change key or main window.
- [Sheet](sheets.md) و[App-modal window](modal-windows.md): الحجب الموثق في `beginSheet` يستهدف النافذة المالكة؛ `runModal` يبدأ حلقة متزامنة للتطبيق. / A sheet targets its owner; `runModal` starts a synchronous app-modal loop.
- [Popover](popovers.md) و[Floating panel](floating-panels.md): ارتباط بعنصر وسياسة إغلاق، أو نافذة معاونة ذات سياسة تركيز. / An anchored surface with dismissal behavior, or an auxiliary window with its own key policy.
- [Stacking](stacking.md) و[Active/inactive](active-and-inactive-windows.md): علاقة التبعية والتنشيط وحالة التركيز تُسجّل كلٌ على حدة. / Separate parent ordering, app activation and window focus.

## الإطار والتحكم والجلسة / Frame, controls and session

- [Traffic lights](traffic-lights.md) · [Title bar](title-bar.md) · [Toolbar](toolbar.md) · [Shadow](shadow.md)
- [Resize](resize.md) · [Drag](drag.md) · [Tabs](tabs.md) · [Utility windows](utility-windows.md)
- [Multiple displays](multiple-displays.md) · [Restoration](restoration.md) · [Mission Control](../05_DESKTOP_SHELL/mission-control.md)

[سيناريوهات التحقق / Verification fixtures](../25_TEST_SCENARIOS/window-management.md) — أوصاف تشغيل، لم تُنفّذ على macOS. / Procedures, not completed macOS runs.

- [L06 resize policy and live transaction](resize.md#l06--resize-policy-and-live-transaction--سياسة-التحجيم-ومعاملة-السحب)
