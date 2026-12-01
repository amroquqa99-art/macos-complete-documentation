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

## G27-06 — Shared interaction semantics (partial)

- `g27-06.search-history`: Apple's design guidance supports recent-search menus, removable history, distinguishable suggestions, scope controls, token filters and explicit empty-result presentation.
- `g27-06.search-overflow`: Toolbar search can shrink to an icon at narrow widths; activation expands the field and moves excess toolbar items to an overflow menu.
- `g27-06.search-placement`: WWDC26 recommends toolbar search for multi-column or detail-content search, and sidebar placement when the sidebar content is the search scope.

Independent Linux candidate: Search scope, text, tokens, query generation, focus, expansion and action overflow are independent. Do not lose typed text, cursor position or command IDs when width changes. Cancel stale results and show scope, pending, empty and failure separately.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.disclosure`: Disclosure controls reveal related functionality; the save sheet is an example. Independent Linux candidate: Collapse preserves input and focus when possible; no unrequested action on reveal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.
