# `window.toolbar` — Window toolbar

**Scope / النطاق:** `NSToolbar` / شريط أدوات AppKit.

| Aspect | العربية / English |
|---|---|
| Placement | أعلى المحتوى وأسفل شريط العنوان أو مدمج به. / Above the content, below or integrated with the title bar. |
| State | `NSToolbarItem` يمثل عنصرًا؛ يمكن تخصيص الأدوات، ويمكن لمعرّف مشترك مزامنة العناصر والحالة بين أشرطة متعددة. / Items can be customized; a shared identifier supports synchronization. |
| Edge | قارن مساحة ضيقة وقوائم فائض وإجراءات مخفية في اختبار منفصل؛ ترتيب الاختزال غير مثبت هنا. / Test narrow widths and overflow; no collapse priority is established here. |
| Translation | احفظ المعرّفات وترتيب الإجراءات مستقلين عن طريقة العرض؛ جرّب GTK أو Qt ضمن التطبيق المالك. / Persist IDs and action order independently of presentation. |
| Verification | `WIN-16`: قارن شريطين بمعرّف مشترك وآخر مستقل، وافحص التنقل بلوحة المفاتيح بعد التخصيص. / Compare shared and independent toolbars, then check keyboard navigation. |

**Evidence / الدليل:** `windows.toolbar-items`; material, dimensions and accessibility behavior are unmeasured / المادة والأبعاد والإتاحة غير مقاسة.

## G27-01 — Golden Gate experience contracts

- `g27.hard-edge`: Automatic scroll-edge style uses a hard edge for free-floating title text.
- `g27.scroll-edge`: Standard floating toolbars gain a continuous top treatment as content scrolls below them, with customizable scroll-edge effects.
- `g27.sidebar`: In adopting AppKit interfaces, edge-reaching sidebars retain background content effects; selected text is semibold and bordered toolbar controls over a sidebar use glass.

Independent implementation boundary: Maintain action IDs, keyboard focus and overflow independently of scroll presentation. Candidate states: no underlap, underlap, hard edge when free-floating title text requires it. No measured transition threshold.

[Experience plan and measurement gates](../G27_EXPERIENCE_PLAN.md). No reference-build capture.
