# G27-17 — Control microstates / الحالات الدقيقة لعناصر التحكم

Baseline inherited: 27.2.1 / 26B131. [G27-06 shared controls](G27_06_UNIFIED_CONTROLS.md) remains the parent contract. This batch uses indexed Apple AppKit/HIG excerpts retrieved 2026-12-01, not private source code or native captures. The distinction between Apple documentation and independently proposed Linux behavior is mandatory. No exact timings, pixels or material coefficients are inferred.

[Machine-readable microstate register](23_DESIGN_TOKENS/g27-control-microstates.json): 14 scoped claims, 16 linked component records, 38 proposed fixtures across 16 existing control IDs. The four remaining G27-06 control IDs retain their prior contracts. All empirical acceptance remains OPEN.

## Interaction semantics / قواعد التفاعل

| Family | Evidence | Independent candidate |
|---|---|---|
| Pointer tracking | [NSTrackingArea](https://developer.apple.com/documentation/appkit/nstrackingarea?language=objc) | Track activation scope, geometry revision, pointer membership and cursor owner; invalidate on owner destruction. Do not make hover a click. |
| Button | [NSControl](https://developer.apple.com/documentation/appkit/nscontrol) | Separate armed target from current pointer position. Outside release cancels ordinary activation. Reentry may restore highlight, not dispatch. |
| Continuous action | [sendAction(on:)](https://developer.apple.com/documentation/appkit/nscontrol/sendaction%28on%3A%29?changes=_11) | Slider preview, service write and acknowledged value are separate; do not enforce a one-shot button rule on continuous events. |
| Menu update | [NSMenuDelegate](https://developer.apple.com/documentation/appkit/nsmenudelegate/menuneedsupdate%28_%3A%29?changes=_1_5&language=objc) | Build current snapshot, validate enabled state, revalidate command at activation; no stale actions. |
| Context menu | [HIG](https://developer.apple.com/design/human-interface-guidelines/context-menus) | Target-bound commands, explicit destructive actions and dismissal without dispatch. |
| Popover | [NSPopover](https://developer.apple.com/documentation/appkit/nspopover?changes=_1) | Explicit close-policy classes; no universal outside-click rule. Separate draft and committed data. |
| Text input | [NSTextInputClient](https://developer.apple.com/documentation/appkit/nstextinputclient?language=objc) | Composition, commit, undo, logical selection, focus and visual highlight separate. |
| Tooltip | [NSView tooltip registration](https://developer.apple.com/documentation/appkit/nsview/addtooltip%28_%3Aowner%3Auserdata%3A%29) | Dwell task tied to target and generation; no global invented hover delay. |
| Save sheet | [allowedContentTypes](https://developer.apple.com/documentation/appkit/nssavepanel/allowedcontenttypes?changes=_8) | Validate content type, extension, target permission and write acknowledgement separately; preserve unsaved data. |
| Outline | [NSOutlineView](https://developer.apple.com/documentation/appkit/nsoutlineview) | Stable row IDs independent of expansion, selection, focus and visible index. |
| Disclosure | [HIG](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | Reveal/collapse associated controls without mutating their data or triggering Save. |
| Progress | [HIG](https://developer.apple.com/design/human-interface-guidelines/progress-indicators?changes=_6) | Unknown total is not zero. Cancellation request is not cancellation result. Hidden visuals should not consume frame callbacks. |

## State and measurement

For every fixture collect reference build, app build, toolkit, logical hitbox and physical bounds, device, scale, color mode, contrast, transparency, motion, locale, input modality, precondition, ordered input trace, action trace, focus trace and presentation timestamps. Pair Mac reference and Linux target with the same fixture; capture before, during and after, including interruption and fallback. Record uncertainty and whether a trace came from instrumentation or visual inspection. Static screenshots cannot establish dispatch order, dwell time or cancellation latency.

Candidate action model: press stores target ID and generation; pointer movement only updates feedback; release dispatches if target remains valid, same generation and inside permitted hitbox; removal cancels. Keyboard/AX use the same authorized dispatcher but do not require pointer hover. Continuous controls use a different event policy. No claim of matching Apple's private state machine.

Candidate menu model: provider update -> snapshot -> validation -> open -> highlight -> revalidate -> dispatch or cancel. A checked command may be highlighted or not, and a disabled command can have a check state. Dynamic menus must never execute a stale destructive action.

Use native GTK/Qt event handling, text input and accessibility rather than global key interception. Profile compositor effects separately; avoid per-frame queries, repeated expensive service writes and timers for invisible controls. No installed host versions or actual GPU/energy effects verified.

## Verification

Synthetic tests validate registry joins and a small independent ordinary-button model only. The tests do not launch AppKit, measure frames or establish stock behavior. D_AI README inspected for explicit scope/acceptance policy; its runtime was not invoked. No independent reviewer, new verified image binaries or host modification. Reference capture and direct gallery resolution remain blocked from earlier rounds.

Next: extend exact native capture and app-specific controls; prioritize actual source image retrieval and precise visual/motion measurements over additional generic prose.
