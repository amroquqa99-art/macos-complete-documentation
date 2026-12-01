# `window.popovers` — Popovers

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | محتوى إضافي مرتبط بعنصر مرئي؛ تاريخ السلوك مؤجل. / Supplemental content anchored to an on-screen view; history pending. |
| 6–9: visuals | موضع مفضّل بالنسبة إلى مستطيل داخل العنصر، يتحرك معه. سياسة القلب قرب الحافة والأبعاد والمواد غير مقاسة. / Placement tracks an anchor rectangle; edge fallback, dimensions and material unmeasured. |
| 10–14: states and I/O | `transient` يُغلق مع معظم التفاعلات؛ `semitransient` عند التفاعل مع نافذة العنصر المرجعي؛ `applicationDefined` يترك القرار غالبًا للتطبيق. يمكن الفصل بالسحب إذا دعمه المفوّض. / Dismissal depends on behavior; delegate support is required for detachment. |
| 15–16: motion and sound | `animates` خيار؛ المدة والصوت غير مثبتين. / Animation is configurable; timing and audio unmeasured. |
| 17–19: dependencies and APIs | `NSPopover`, `show(relativeTo:of:preferredEdge:)`, `NSPopover.Behavior`, `window.focus`. |
| 20–23: edge cases and accessibility | اختبر حافة الشاشة، وزوال العنصر، وعودة التركيز بعد الإغلاق، والنقر داخل نافذة المرجع وخارجها. / Compare owner and non-owner clicks, edge placement, missing anchor and focus return. |
| 24–25: implementation | افصل حساب الموضع عن سياسة الإغلاق، وتتبّع تغيّر العنصر ما دام مرتبطًا. / Separate placement from dismissal and update geometry while attached. |
| 26–29: evidence and acceptance | `windows.popover-anchor`. حرّك العنصر وقِس ثبات الارتباط؛ كرّر اختبارات النقر لكل سياسة على حدة. / Move the anchor and test dismissal independently for each policy. |
| 30–32: status and limits | عقد AppKit الرسمي؛ السلوك البصري وحدود الشاشات على البناء غير مختبرة. / API documented; build-specific visuals and edges untested. |

## G27-06 — Shared interaction semantics (partial)

- `g27-06.popover-draft`: HIG advises that work should not be discarded merely on incidental dismissal; use explicit cancellation to discard changes.
- `g27-06.qt-popup`: Qt Quick Popup separates requested focus from active focus and provides explicit dismissal policy; default outside-press closure must not be assumed suitable for every modal workflow.

Independent Linux candidate: Track anchor, focus, close policy and draft separately. Incidental dismissal preserves work or commits only where explicitly designed and documented; explicit cancel can discard. Reposition on anchor movement, close or detach when permitted, never create a detached panel by accident.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.popover`: Transient, semitransient and application-defined popovers have different dismissal policies; exact AppKit closing interactions are not guaranteed. Independent Linux candidate: Model explicit close cause and scope; preserve dirty draft unless explicit discard policy; restore focus to live anchor.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menubarextra-scenes`: SwiftUI MenuBarExtra is a persistent menu-bar scene with automatic, menu and popover-like window styles. A menu-only utility app can terminate when its extra is removed; LSUIElement hides it from Dock and app switcher.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-custom-sheet-popover`: Custom sheets and popovers may not dismiss correctly with trackpad or mouse scrolling. Prefer system UISheetPresentationController or SwiftUI sheet; custom UIPanGestureRecognizer implementations should set allowedScrollTypesMask to .continuous or .all as appropriate.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
