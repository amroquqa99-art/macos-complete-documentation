# G27-06 — Unified control and interaction contracts

Current macOS 27 family; target 27.2.1 (26B131). Partial documentary coverage. This is a clean-room implementation contract for Fedora/GNOME and cooperating applications, not a claim of private Apple code or measured visual parity.

## Evidence and scope

Direct: WWDC26 Design intuitive search experiences (lines 176–179, 220–255), GTK input handling, libadwaita 1.10 AlertDialog response, Qt Quick Controls 6.11.3 Popup. Apple HIG role/sheet/popover/alert/menu excerpts are indexed author guidance; canonical HIG opens for sheet, popover, alert and menu returned JS-only pages. Full Keyboard Access 27 direct fetch returned HTTP 429, so no new claim is made about its key sequences. See g27-06.* registry records. Design guidance is not a capture of stock applications or exact SDK behavior. D_AI README was inspected for task contracts and truthful acceptance; its local runtime and subagents were not run.

## Shared control contract

Machine-readable inventory: [g27-control-contracts.json](23_DESIGN_TOKENS/g27-control-contracts.json). 20 candidate controls linked to existing Atlas records. The catalog is an implementation inventory, not an exhaustive Mac control count. Each adapter must expose stable instance/action IDs, semantic role, accessible name/value/state, enabled and busy state, reason for denial when available, visible focus, pointer state, activation target, logical selection, scope and locale. Keep action identity independent of labels, glyphs, animation, window scale and layout. Role is semantic, not a visual color alone.

| Family | State and interaction requirements | Linux implementation boundary |
|---|---|---|
| Buttons/toggles | Hover does not invoke; press tracks original target; cancellation on invalid release; explicit activation once. Check/selection separate from focus. Busy operation rejects repeat activation unless repeat is supported. | Prefer native Gtk/Qt control and action model; custom visuals must retain accessibility and keyboard behavior. |
| Slider | Distinguish preview from committed value, clamp domain, respect keyboard step, expose units; reconcile service-confirmed value and failed write. | Native range widgets, service adapter for system settings; do not fire expensive operations every render frame. |
| Text/search | Editing, IME preedit, committed text, scope, token filters, suggestions, pending/empty/error and disabled state independent. | Keep query-generation/cancellation in shared logic; actual field/IME ownership stays in toolkit. |
| Menu/context menu | Stable command and target IDs; label/shortcut/check state derived; submenu and focus lifetime distinct. Disabled or stale commands cannot execute. | GtkPopoverMenu or Qt Menu; shell menu only for cooperating exported commands, never fake global menu integration. |
| Popover | Anchor ID/rect, owner, open/close policy, edit draft, focus and animation separate. Reflow on resize; revalidate anchor; avoid accidental discard on outside click. | GtkPopover/Qt Popup; explicit closePolicy, app-owned anchor; compositor positions only within supported surface protocols. |
| Sheet/alert | Document vs application scope; queue per owner; visible request/response ID; explicit commit/cancel; no implicit success from dismissal. | Adapter for owned dialogs; AdwAlertDialog close-response and Qt Dialog accepted/rejected are distinct from business result. Do not impersonate OS authorization prompts. |
| List/tab | Focus, selection, active content and order independent; stable IDs survive reorder and overflow; preserve keyboard/AX traversal. | Use native selection model; focus recovery to surviving element on removal. |
| Progress/tooltip | Indeterminate is not 0%; completed not inferred from elapsed time; tooltip never substitutes for accessible label. | Render semantic state; stop animations when invisible or settled. |

Candidate control lifecycle: idle -> pressed -> release(valid target) -> action pending -> success/error; cancellation can occur before dispatch. A repeated asynchronous completion cannot mutate another action generation. Keyboard and accessibility invocations use the same dispatcher; never require a mouse path for essential actions.

## Search — WWDC26 implementation handoff

Apple presents search field affordances (search symbol, placeholder, clear control) and context-specific placement. On Mac, choose trailing toolbar for broader/multi-column content, sidebar when filtering sidebar content, dedicated search section where appropriate. Under width pressure, toolbar field can collapse into an icon; when activated it expands and overflows other commands. Recent searches can appear in menus; provide removal; suggestions and filters must communicate scope, with a useful no-results state.

Candidate state machine: collapsed -> expanded/idle -> editing (including IME composition) -> querying -> results/empty/error; Escape first dismisses the active suggestion layer where defined, then leaves search according to explicit per-app policy. Clear query does not delete search history unless requested. Each asynchronous request carries query generation, owner and scope. Ignore a response from an old generation even if the text happens to match. Preserve query, cursor and selection through resize; overflow projection changes presentation, not command availability. No numeric breakpoint, debounce, history size or motion duration is asserted as Apple's. Avoid private query logs; retention and opt-out explicit.

## Dialog and keyboard routing

Per-owner FIFO sheet requests, each with unique stable request ID. On owner destruction resolve pending requests as cancelled, not success. Scope blocks only intended windows; app-modal is not global-system modal. Nested popovers/menu surfaces use explicit focus restoration to a surviving anchor or owner default. For destructive operations require an explicit action and revalidate target; default Return must not execute destructive work. Escape or system close is cancellation/dismissal policy, not automatic destructive or successful action. Preserve unsaved work across incidental popover dismissal. For authentication delegate to actual authorized platform services (e.g., polkit) and never collect credentials through imitation UI.

Candidate routing order: reserved host shortcut -> active modal scope -> explicit focused widget/IME handling -> application action -> fallback. Real GTK propagation/accelerator ordering differs; the adapter must inspect event consumption and not intercept text input incorrectly. Map platform commands individually; Super/Ctrl/Alt collision audit, Arabic/English input source changes, repeated keys and composed Unicode are mandatory. Do not globally replace Ctrl with Super. Keep visible focus, selected text and active window distinct; restore focus only to an eligible visible target. Full Keyboard Access behavior on 26B131 must be captured separately; no claim of matching VoiceOver with Orca.

## Visual tokens and acceptance

For each control record dimensions in logical/device units, typography roles, hitbox vs visible bounds, border and focus geometry, semantic colors, icon alignment, corner profile, active/inactive material, state transition timing and accessibility overrides. Reuse G27-04 reference token discipline; no new numeric Apple values. Capture normal, hover, pressed, keyboard focus, disabled, busy, error, selected, mixed and narrow-width variants where applicable. Test 1x/2x/fractional scale, Arabic/English, light/dark, Show Borders, Increase Contrast, Reduce Transparency and Reduce Motion. Document adapter differences and fallback rather than claiming that all third-party apps can be styled uniformly.

Reference fixtures (not run on Mac):
- C01–C03: button release inside/outside, repeat while pending, keyboard/AX activation; verify same semantic action exactly once.
- C04–C06: toggle/slider external update, failed service write, keyboard step and mixed selection; inspect actual value and feedback.
- C07–C09: search narrow/wide toolbar, recent removal, scope/filter, stale async response and Arabic IME; compare visible focus and cursor retention.
- C10–C12: context-menu target removed before selection; disabled command; nested submenu Escape and focus return.
- C13–C15: popover dirty draft, outside press vs explicit cancel, owner resize/removal; verify preserved work and anchor behavior.
- C16–C18: two sheet requests on owner A, owner B interaction, owner destruction; ensure correlated responses and cancellation.
- C19–C21: alert default/explicit destructive action, system close/keyboard cancellation, concurrent async completion.
- C22–C24: accessibility traversal with Orca/VoiceOver separately, RTL and multiple scale factors, reduced effects and high contrast.
- C25–C27: theme/adapter disabled, app nonparticipation, repeated enable/disable and failure recovery; inspect native fallback, settings rollback and resource cleanup.

## Implementation order and completion gate

First build shared semantic action, query and dialog lifecycle models; then separate native toolkit adapters and appearance tokens; then instrument paired real Mac/Linux runs. Use capability/version probes before selecting Qt/GTK APIs. Synthetic tests verify policy only, not rendered UI. Pin dependencies and record owned settings; test in a disposable session before deployment. No host change made here. No empirical acceptance, independent reviewer or full control coverage is claimed. Continue G27-07 font, icon, scaling and RTL documentary work; G27-05 measurement remains open.

Sources: [WWDC26](https://developer.apple.com/videos/play/wwdc2026/292/), [Apple buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Apple popovers](https://developer.apple.com/design/human-interface-guidelines/popovers), [GTK input](https://docs.gtk.org/gtk4/input-handling.html), [Adw response](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/signal.AlertDialog.response.html), [Qt Popup](https://doc.qt.io/qt-6.11/qml-qtquick-controls-popup.html). Exact access/scope in registry.
