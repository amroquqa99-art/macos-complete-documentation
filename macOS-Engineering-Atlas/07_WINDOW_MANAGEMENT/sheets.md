# `window.sheets` — Document-modal sheets

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | Sheet من AppKit مرتبطة بالنافذة المستقبِلة. التاريخ مؤجل. / Document-modal dialog attached to the receiving window. |
| 6–9: visuals | Sheet لا تعرض عنوان النافذة وفق عقد `beginSheet`، مهما كان `title` أو `titleVisibility` أو `styleMask`. هندسة الارتباط غير مقاسة. / The sheet window has no displayed title under this API; attachment geometry is unmeasured. |
| 10–14: states and I/O | `beginSheet` مع عدم وجود Sheet معروضة يعرضها ويجعلها key؛ وإلا يضعها في الانتظار ويعيد التحكم فورًا. معظم أحداث النافذة المالكة تُمنع ما دامت ظاهرة. / Present and make key, or queue behind the presented sheet; most events targeted at the owner are suppressed. |
| 15–16: motion and sound | الانتقال والصوت وReduce Motion غير مقاسة. / Motion, sound and Reduce Motion deltas unmeasured. |
| 17–19: dependencies and APIs | `window.modal-windows`, `window.focus`, `NSWindow.beginSheet`, `NSApplication.ModalResponse`; لا يدخل مسار العرض وضع run loop خاصًا. / No special run-loop mode is entered for this operation. |
| 20–23: edge cases and accessibility | اختبر إغلاق النافذة المالكة بانتظار Sheet، وضياع الشاشة، والتنقل وعودة التركيز مع VoiceOver. النتائج غير مرصودة. / Owner close, display loss, traversal and focus restoration require fixtures. |
| 24–25: implementation | اعزل حالة الانتظار لكل نافذة مالكة. اربط نتيجة الإغلاق بالطلب الصحيح لا بآخر Sheet أُنشئت. / Scope pending requests to their owner and correlate modal responses. |
| 26–29: evidence and acceptance | `windows.sheet-queue`. افتح S1 ثم اطلب S2 لنفس المالك؛ افحص ترتيب العرض وهوية الاستجابة، وافحص أن النافذة B ليست هي مستقبِل الحجب المذكور في العقد. / Check presentation order and response correlation; observe another window separately. |
| 30–32: status and limits | موثّق في API؛ لا تعميم على كل حوارات SwiftUI أو كل مسارات الأحداث. / API-scoped; do not generalize to all dialogs or event types. |

## G27-06 — Shared interaction semantics (partial)

- `g27-06.sheet-card`: HIG describes a rounded card-like sheet above its parent window; this does not establish dimensions or presentation timing.

Independent Linux candidate: Queue per stable owner; only its front sheet takes input in the candidate scope. Record explicit outcome, correlate response to request ID, resolve queued requests on owner destruction, restore valid focus; do not report cancellation as successful save.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-17 — Control microstates (partial)

- `g27-17.save-panel`: Save panels can constrain content types and prompt about other extensions when configured to allow them. Independent Linux candidate: Validate filename, type and actual backend permission separately; never treat a dialog response as successful write.
- `g27-17.disclosure`: Disclosure controls reveal related functionality; the save sheet is an example. Independent Linux candidate: Collapse preserves input and focus when possible; no unrequested action on reveal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.window-radius`: macOS 27 gives every window the same tighter corner radius. Apple does not publish a numeric radius here; keep point/pixel radius null until native captures are measured.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-custom-sheet-popover`: Custom sheets and popovers may not dismiss correctly with trackpad or mouse scrolling. Prefer system UISheetPresentationController or SwiftUI sheet; custom UIPanGestureRecognizer implementations should set allowedScrollTypesMask to .continuous or .all as appropriate.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
