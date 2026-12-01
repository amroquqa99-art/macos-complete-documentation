# G27-02 — Desktop shell interaction contracts

Status: partial; family documentation and secondary observations, no calibrated 26B131 capture. See registry IDs g27-02.* and the seven prior G27-01 component records. This is a candidate Linux design, not Apple implementation disclosure.

## Visual anatomy and implementation ownership

| Surface | Independent layers | Owner / fallback | Unknown reference values |
|---|---|---|---|
| Menu bar | backdrop, app menu region, status region, safe-area exclusion, overflow, popup | Shell; app actions only from cooperating app adapters | bar height, optical insets, overflow ordering, popover geometry |
| Dock | backdrop, pinned/running projection, tiles, indicators, badge, tooltip, menu | Shell with compositor window service; no arbitrary PID killing | tile size, gaps, scale curve, icon indicator shape/color, edge threshold |
| Control Center | anchor, panel, layout grid, controls, popovers, service state, privacy indicators | Shell with authorized service adapters; unsupported controls disabled with reason | columns, corner radius, material, slider thumb, transition curves |
| Window controls | chrome, title text, red/yellow/green targets, hover menu, active/inactive state | App-owned decorations or compositor-owned frame; never both | radius, control diameter, pitch, title baseline, hover delay |

Use original assets. Separate reference tokens from candidate values. For each listed unknown, record source build, display scale, capture digest, measured units, uncertainty and sample count; null until measured. Do not use screenshots from different versions as numeric substitutes.

## Candidate state contracts

- Dock application status: not running / foreground or window-owning / confirmed post-quit background work / unknown. Pinned, badge, window count and notification history are separate fields. Reopen and request-stop are distinct explicit actions; denied or failed stop is not reported as completed. First-background notice is scoped to a stable application identity.
- Menu overflow: retain stable item IDs and their configured order, allocate only within available space after reserved regions, expose hidden controls by an accessible overflow action. Do not assign Apple item priorities from an independent algorithm. Preserve focus across layout changes; handle display disconnect and narrow widths. Apple release article and September Ars review differ on overflow/notch behavior; compare dates and configurations rather than merging their observations.
- Control Center: service confirmed value, pending request, failure and unavailable states distinct. Edit layout cannot toggle a service. Drop reorder cannot lose a control identity. Back/escape closes a subpanel before dismissing its parent. Privacy indicator comes only from a trustworthy sensor-use provider; unknown is not inactive.
- Window: close, minimize, fill, zoom and fullscreen distinct actions. Title-bar double-click configured independently of green button hover menu. Dispatch one action per activation. During a gesture or animation, cancel/rebase on changed target or display; exact Apple policy still needs measurement.

## Reference scenarios (unexecuted)

| ID | Setup/action | Capture |
|---|---|---|
| G27S01 | Add, move, remove a Dock shortcut | Identity, insertion/removal cue and animation |
| G27S02 | Quit disposable app that continues approved background work, repeat | First/repeated notices, hover, indicator and contextual menu |
| G27S03 | Reopen or request-stop from Dock; deny/fail operation | Service transition and notification, no false success |
| G27S04 | Vary menu-bar width, notch and connected display | Visible/hidden item order, overflow trigger and keyboard access |
| G27S05 | Compare battery with percentage on/off, AC and battery | Geometry, text contrast, accessible value |
| G27S06 | Open app menus in built-in and third-party apps | Glyph presence, shortcut labels and focus order |
| G27S07 | Edit Control Center, reorder and remove/add controls | Layout changes without service-value mutation |
| G27S08 | Adjust sound or brightness and compare external changes | Pending/confirmed state and external synchronization |
| G27S09 | Exercise camera/mic separately and together with consent | Privacy indicator, attribution and timing |
| G27S10 | Hover/click red/yellow/green controls with mouse and keyboard | Action targets, focus, appearance and menu |
| G27S11 | Try four title-bar double-click settings | Separate frame/space effects and configured minimize destination |
| G27S12 | Repeat above with light/dark, reduce motion/transparency, RTL, 1x/2x and multi-display | Paired geometry and event traces |
| G27S13 | Interrupt animation, disconnect output, lock/unlock session | Recovery, stale focus, cleanup and no duplicate activation |

## Linux handoff and rollback

Read-only host inventory first: GNOME Shell version, Mutter package, session type, display layout, GPU driver, supported extensions, active shortcuts and relevant settings schemas. Select one owner for each operation; do not install overlapping Dock/panel/window-management extensions or override the lock screen. Per GNOME extension guidance, allocate shell objects/signals/loop sources only during enable and remove them during disable; keep Gtk/Adw preference widgets outside the Shell process; declare only tested shell versions. Use the GNOME guide as implementation guidance, not a claim of verified host compatibility.

Before any live deployment: record baseline settings and enabled extensions, use a nested or disposable test session, define a reversible per-key configuration transaction, confirm actual host APIs, test enable-disable-enable and session lock/unlock, restore only settings owned by the change. Avoid reset of unrelated user preferences. If an adapter fails, keep native controls and report degraded capability. No changes to the user's machine in this batch.

Next G27-03: Notification Center/widgets, gesture recognition and overview interactions. Continue unresolved shell details, material/token measurement, and remaining P0 rows. All acceptance states remain OPEN.
