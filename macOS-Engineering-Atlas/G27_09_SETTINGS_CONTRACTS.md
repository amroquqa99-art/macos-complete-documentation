# G27-09 — System Settings and service ownership

Target macOS 27.2.1 / 26B131. Partial documentation, not runtime equivalence. Source registry g27-09.* distinguishes directly inspected macOS 27 Appearance and GIO/NetworkManager API documentation from indexed Apple upgrade guidance. General Settings, Desktop & Dock and user-guide overview direct attempts returned 429. Existing Atlas claims retain their previous scope; do not imply new direct verification. No full pane inventory/order, stock default, screenshot measurement or host write is asserted.

## Appearance — directly documented 27-family rules

| Preference | Observable documented behavior | Independent candidate binding |
|---|---|---|
| Appearance | Light/Dark/Auto; Auto follows Night Shift schedule or local sunrise/sunset if absent; waits at least one minute idle | preference vs effective mode vs next scheduled transition; respect actual idle and location permissions |
| Liquid Glass | clear-to-heavier tint slider described for app icons in this specific guide | normalized candidate slider; no numerical Apple range or universal material effect inferred |
| Accent / text highlight | separate color preferences | distinct semantic roles; do not overwrite text highlight on accent change |
| Icon/widget style | default, dark, clear, tinted; conditional light/dark/auto choices | style and eligible sub-options; use G27-04 material fallback |
| Folder color | separate option for Default/Dark/Clear; combined icon/widget/folder color when Tinted | separate stored preference from effective rendered value; no unverified color defaults |
| Sidebar size | small/medium/large changes sidebar icon and text sizes in listed apps | participating toolkit role metrics; no assumed dimensions |
| Wallpaper tint | certain window areas can reflect wallpaper color | bounded semantic material adapter, not private window capture |
| Scrollbar visibility | device-dependent, only while scrolling, always | per-toolkit implementation; input-device awareness |
| Scrollbar click | page or jump; Option-click temporarily swaps behavior | semantic modifier mapping per app; track action is not thumb drag |

The indexed Apple guide for macOS 27 upgrade names General > Software Update. It does not establish the full General pane contents. Earlier Dock, accessibility, Finder and window-management records are reused, not newly verified by this round.

## Settings catalog and navigation

[Machine-readable catalog](23_DESIGN_TOKENS/g27-settings-catalog.json) contains 72 candidate settings in 14 implementation domains. Group order is not claimed to reproduce macOS. Each setting has stable ID, typed value, candidate owner, Atlas link, scope, unknown default, unbound backend key and OPEN acceptance. Add actual localized labels, path, nested sections, visibility predicate, supported domain, reset semantics and source fixture as each pane is audited. Inventory is not exhaustive.

Candidate navigation: stable pane/subpane/control IDs, history and active selection independent of scroll and width. Search indexes localized titles/synonyms and semantic IDs, not private backend values; deep links are internal candidate routes with capability checks, not undocumented Apple URL schemes. Preserve focus when narrowing; return to valid control after nested dialog; no hidden or disabled action executes merely because search finds it. Explain unavailable, managed, authorization-required and denied states. Record layout, badges, search highlights, animation and keyboard traversal on real reference before assigning values.

## Service contract

UI must represent requested value, backend-confirmed value, availability, writable state, permission, request generation and error separately. Backend owner determines actual state. Observe external writes without feeding them back as user actions; re-read on change and writable notifications. In GSettings connect signal before reading key; initialize only after successful capability/read check. Bind only present schemas/keys and valid values; use backend readback and actual downstream behavior. A delayed GSettings instance retains staged values until apply; its revert drops unapplied changes only. No assumption of a cross-service transaction or ability to undo already applied settings. Immediate and staged modes are explicit and adapters do not mix them silently.

Lifecycle: capability probe -> read current value -> validate proposed change -> authorize when needed -> stage or request -> authoritative readback -> confirmed / rejected / uncertain / partial. Cancel stale requests and ignore old responses; if outcome uncertain reread backend. Do not execute action from value notification. Lockdown or permission change between read and commit must be rechecked. Never store passwords, pairing secrets or tokens in the UI journal. Real authentication delegated to native authorized service, not an imitation dialog.

## Linux ownership candidates

| Domain | Owner candidate | Boundary |
|---|---|---|
| Appearance / Dock / windows | desktop settings, own renderer, shell/compositor | probe schema and version; no blanket theme reset |
| Input / accessibility | compositor, desktop accessibility services | retain hardware capability and user preferences; no duplicate global gesture owners |
| Network / VPN | NetworkManager | per-device checkpoint, authorization and active-state readback |
| Displays | compositor | preserve known working mode and confirmation/recovery; do not assume private API stability |
| Sound | PipeWire/WirePlumber | stable node identity, disappearance and external updates |
| Bluetooth | BlueZ | pairing requires actual authorized interaction |
| Power | UPower/logind and installed power profile provider | distinguish actual battery/device capability; no firmware emulation |
| Notifications / Focus | shell and daemon | privacy and delivery policy, not Apple Focus sync |
| Updates | native Fedora update mechanism | user-approved download/install/restart; not Apple upgrade protocol |
| Privacy / accounts | portals and native services | no blanket permission equivalence; exclusive Apple account features explicitly unavailable |

Except the specifically sourced GIO and NetworkManager APIs, this is an unverified integration candidate list. Probe actual installed service names, protocol/API versions, permission state and supported values read-only before wiring. Do not install new services or modify live settings in this research pass.

## Reversible change policy

Create per-key journal of original effective value and whether user override existed, expected revision where available, intended write and observed post-write value; retain no sensitive values. For a rollback, only restore keys owned by this transaction and whose current state still matches the observed write (plus revision when backend provides one); conflict prompts or skips instead of overwriting later user changes. Compare-and-set must be backend-atomic when available; if unavailable, report race and use best-effort only. Original absence of override is distinct from writing a default; restore by documented reset only when verified. Delay/revert handles uncommitted values; committed changes require compensating operations. Scope network checkpoint to intended devices, explicit nonzero timeout and owned checkpoint ID; validate returned rollback status for each device. Never destroy all checkpoints. On partial failure expose actual outcome and recover using native settings; no universal rollback guarantee.

## Reference fixtures (not run)

S01–S05: Light/Dark/Auto, schedule/no schedule and idle boundary; separate accent and highlight; conditional icon/widget and folder style choices.
S06–S09: sidebar size in Finder and participating apps, wallpaper tint, device-dependent scrollbar, page/jump and modifier.
S10–S13: pane/search/deep-link navigation, narrow window, RTL and keyboard/assistive technology; absent and managed options.
S14–S18: external update, denied permission, unsupported hardware, stale async response, staged cancellation vs applied rollback.
S19–S23: wireless hardware/software disagreement, scoped network checkpoint timeout, per-device rollback error, concurrent modification, service restart.
S24–S27: display mode recovery, audio device removal, update requiring restart, permission changes and no false success.
S28–S30: backup/rollback of owned settings, user edits after apply, adapter disabled and native fallback. Test on disposable configuration with explicit authorization and document original values; no secret collection.

All empirical acceptance OPEN. G27-05 remains hardware-blocked. G27-09 does not complete all System Settings panes. Next per-pane scope, keyboard/accessibility and Spotlight. Sources: [Apple Appearance 27](https://support.apple.com/en-euro/guide/mac-help/mchlp1225/27/mac/27), [GSettings](https://docs.gtk.org/gio/class.Settings.html), [changed](https://docs.gtk.org/gio/signal.Settings.changed.html), [writable](https://docs.gtk.org/gio/signal.Settings.writable-changed.html), [NetworkManager](https://networkmanager.dev/docs/api/latest/gdbus-org.freedesktop.NetworkManager.html). Exact access, locators and scope in registry.
