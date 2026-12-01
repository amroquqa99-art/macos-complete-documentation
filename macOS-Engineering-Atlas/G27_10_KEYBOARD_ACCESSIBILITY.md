# G27-10 — Keyboard and accessibility contracts

Status: partial; target 27.2.1 / 26B131. Direct 27-family Full Keyboard Access and intro guides; rolling shortcut and accessibility settings guides are separate sources. 27 keyboard settings indexed only after direct HTTP 429. Direct GTK 4.24.1 ShortcutScope, portal GlobalShortcuts v2, AT-SPI and Orca documentation, not installed capability. No runtime measurements or claims of equivalent screen readers.

## Documented input inventory

[Shortcut contracts](23_DESIGN_TOKENS/g27-shortcut-contracts.json) lists 66 context-scoped bindings, with source and locator per entry, actual Linux binding null. This is not the full Mac shortcut list. Distinguish app switching, app-window cycling, hide and minimize, close and quit, selected-file preview, text editing, Full Keyboard Access, screenshot capture. The rolling support article warns that text editing and layout behavior can differ across apps. A Cmd-Grave reference binding must be checked against the actual keyboard layout. Fn may be firmware-managed; availability is not assumed.

## Focus and accessibility

Full Keyboard Access provides separate traversal of elements and groups, shell entry points, search, help and window/app chooser. It supports a customizable highlight and bindings, with a restore-defaults operation that removes custom advanced bindings. Pass-through mode temporarily suspends the feature; distinguish basic Keyboard navigation. Implement a separate semantic focus model, not a decorative border attached to hover. Track keyboard focus, accessibility focus, active window, selection, modal owner and input mode independently. When a target disappears, revalidate focus within the correct scope; do not focus a hidden or disabled target. A visible focus indicator cannot be replaced by sound alone.

Sticky Keys and Slow Keys are independent input processing preferences: sequential modifiers and delayed acceptance, with optional feedback. Delegate to native accessibility layer where supported; never duplicate key latching or timing filters. Accessibility Keyboard has separate appearance and dwell settings. Preserve a native means of disabling or pausing candidate behavior. Capture keyboard-only task completion, Arabic IME and switch-control interaction separately. Orca uses AT-SPI for speech/braille; treat it as an independent accessible experience. AT-SPI action invocation and focus request are distinct; only visible/showing geometry is meaningful. No VoiceOver parity inferred.

## Routing and conflict policy (independent candidate)

- Resolve by explicit action identity, current layout, seat/device, focused owner, modal context, input composition, and enabled accessibility mode. Shell actions require actual shell/compositor authority; app actions are delegated only to cooperating apps. Preserve native terminal Ctrl bindings, text editing and user bindings. No wholesale Ctrl-to-Super rewrite.
- A reserved host binding or existing user choice is not displaced implicitly. Report conflicts with owner/context; only apply scoped remapping after user approval and reversible journal. Do not suppress native emergency accessibility access. Duplicate active binding in overlapping contexts is an unresolved conflict, not a priority guessing game.
- GTK root scope is not OS-global. Portal registration uses an authorized session with application-chosen IDs, may return a subset of requested bindings, and exposes effective trigger descriptions. Track session generation, grant set, activation/deactivation and change notifications; a stale or revoked grant must not invoke an action. Optional activation token must be passed through native window activation where supported. Portal timestamp base unspecified: no direct comparison with presentation clocks.
- No global keyboard capture, privileged input injection or keylogging. Probe supported compositor/portal and accessibility APIs on target before selection. Do not handle an event in both shell and toolkit. Distinguish first press, repeat (only where supported), release, cancellation, and IME preedit/commit. Avoid invoking shortcuts from a focus-change signal.
- For a modifier-held app switcher, snapshot eligible applications with stable identities, update highlight while cycling, revalidate target on commit, restore initial focus on cancel if valid. Candidate window cycling scope is the active application only. Exact Apple layout, ordering exceptions, release behavior and animation need measurement.

## Reference test fixtures (unexecuted)
K01–K04: physical key mapping, Arabic/English layout change, per-app and shell bindings, Fn availability.
K05–K08: application switch vs window switch, hide/minimize/close/quit distinction, stale target removal, cancel during transition.
K09–K12: copy/paste, text ranges, word/character delete, terminal and composed text routing.
K13–K16: Full Keyboard Access next/previous, group traversal, shell entry and return, focus highlight settings.
K17–K20: advanced bindings/reset, pass-through vs normal navigation, Sticky Keys, Slow Keys and feedback.
K21–K24: screen reader name/role/action, focus recovery, keyboard-only dialog exit, onscreen keyboard appearance/dwell.
K25–K28: portal partial grant, changed/revoked binding, session restart, duplicate event/repeat.
K29–K32: conflicts with user/reserved keys, rollback owned bindings, nonparticipating apps, RTL and multi-display under load.

For each fixture record input/layout/device, user settings, owner, action, before/after state, focus trace, latency and reference evidence. Do not capture typed credentials or personal content. Candidate tests below exercise policy, not live GTK, GNOME, portal or Mac behavior. All empirical acceptance OPEN. G27-05 hardware calibration remains blocked. Next: Spotlight, app launcher, search providers and actions.

Sources: [27 Full Keyboard Access](https://support.apple.com/en-au/guide/mac-help/mchlc06d1059/27/mac/27), [27 intro](https://support.apple.com/en-lamr/guide/mac-help/mchld6b9e240/27/mac/27), [rolling shortcuts](https://support.apple.com/en-asia/102650), [accessibility keyboard settings](https://support.apple.com/en-in/guide/mac-help/mchlae61a6de/mac), [GTK scope](https://docs.gtk.org/gtk4/enum.ShortcutScope.html), [GlobalShortcuts portal](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.GlobalShortcuts.html), [AT-SPI](https://gnome.pages.gitlab.gnome.org/at-spi2-core/libatspi/class.Accessible.html), [Orca](https://gnome.pages.gitlab.gnome.org/orca/help/nb/introduction.html).
