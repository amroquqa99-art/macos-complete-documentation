# G27-12 — System lifecycle, authentication and resource contracts / دورة حياة النظام والطاقة

Status: documentary research and independent candidate design, not runtime parity. Reference configuration follows G27_EXPERIENCE_PLAN (27.2.1 / 26B131); these indexed excerpts do not establish exact point-build behavior. Target candidate Fedora 45 GNOME/Mutter Wayland, actual versions unprobed. All fixtures OPEN.

## Evidence boundaries
- **sleep** — [source](https://support.apple.com/en-euro/guide/mac-help/mh10330/27/mac/27). Indexed macOS 27 guide; direct request HTTP 429. Sleep/wake guidance distinguishes waking from cold startup; eligible Touch ID or Apple Watch can replace password entry.
- **lock** — [source](https://support.apple.com/en-am/guide/mac-help/mh11784/mac). Indexed rolling guide; direct request HTTP 429. Lock Screen settings include login-window power buttons and login accessibility options.
- **keys** — [source](https://support.apple.com/en-ie/102650). Indexed rolling Apple shortcut article. Control-Command-Q locks the screen; Option selection of logout, shutdown or restart bypasses the confirmation dialog.
- **auto-login** — [source](https://support.apple.com/en-my/102316). Indexed rolling Apple support article. Automatic login during startup does not imply automatic unlock after sleep, logout or switching users.
- **lid** — [source](https://support.apple.com/en-tm/120622). Indexed Apple silicon laptop guidance. Supported Apple silicon laptops can start when their lid opens or external power is attached; this is hardware-dependent.
- **memory** — [source](https://support.apple.com/en-euro/guide/activity-monitor/-actmntr1004/mac). Indexed rolling Activity Monitor guide. Memory pressure depends on multiple indicators including free memory, swap rate, wired and file-cached memory.
- **login1** — [source](https://www.freedesktop.org/software/systemd/man/256/org.freedesktop.login1.html). Indexed upstream version 256 manual; not installed-host evidence. PrepareForSleep signals bracket sleep transitions; delay inhibitors allow bounded preparation.
- **inhibit** — [source](https://wiki.freedesktop.org/Software/systemd/inhibit/). Indexed upstream systemd guidance. Listening for preparation signals without a delay inhibitor is racy; delay ownership and deadlines matter.
- **lid-owner** — [source](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html). Indexed rolling upstream manual. A low-level inhibitor can transfer responsibility for lid/key handling from logind; do not create two competing handlers.
- **kernel-sleep** — [source](https://docs.kernel.org/admin-guide/pm/sleep-states.html). Indexed rolling upstream kernel documentation. Supported system sleep states are kernel and platform dependent; suspend-to-RAM and suspend-to-idle must not be equated.
- **runtime-pm** — [source](https://docs.kernel.org/power/runtime_pm.html). Indexed rolling upstream kernel documentation. Device runtime power state and system-wide sleep state are distinct.
- **plymouth** — [source](https://www.freedesktop.org/projects/plymouth/). Indexed upstream project overview. Plymouth supports boot-time splash themes; firmware-owned screens are not covered by that claim.
- **upower** — [source](https://upower.freedesktop.org/docs/upower.1.html). Indexed upstream CLI manual. UPower exposes battery and device information with enumeration and monitoring commands.
Apple direct lock and sleep requests returned HTTP 429. Indexed documentation is weaker than inspected full content; no claims about exact pixel geometry, animation curves, default timeout, colors or boot duration. No firmware or proprietary security implementation equivalence.

## Visual journey / رحلة المستخدم
| Surface | Candidate visual and interaction contract | Ownership / fallback |
|---|---|---|
| Firmware and boot menu | Keep native accessible recovery; no claim of theme control before OS ownership | UEFI/vendor; safe existing entry |
| OS splash | Licensed original mark and real progress if available; otherwise indeterminate; no fake percentage; preserve password prompt, diagnostics and escape route | Plymouth/initramfs; stock theme |
| Disk unlock | Explicit secure prompt; keyboard layout, failed attempt, focus and accessibility; no session content | cryptsetup/initramfs; native prompt |
| Greeter | Separate account identity, background, credential focus, input language, keyboard navigation, optional session/power actions; neutral error; do not reveal whether hidden account exists | GDM/PAM; stock greeter |
| Desktop handoff | First visible frame != interactive shell; avoid bright flash and premature controls; restore display configuration and background when ready | GDM/session/Mutter; stock transition |
| Lock/saver | Idle display blanking, saver, explicit lock and sleep are separate states; retain wallpaper only if safe, redact private notifications, route keyboard to lock surface | GNOME Shell; native lock |
| Wake | Display comes back before or after device readiness; keep authenticated surface required by policy; no fake success | kernel/logind/shell |
| Logout/restart/shutdown | Confirmation and unsaved work handling before irreversible dispatch; cancellation restores focus; show pending/denied/failed distinctly; no theme controls after firmware takes ownership | session manager/logind; stock confirmation |

Geometry capture: screen bounds, safe areas, mark and progress bounding boxes, background crop and color, avatar/input/control dimensions, focus ring, cursor state, error text wrapping, button positions, contrast, font metrics, z-order and occlusion. Sample light/dark, reduced motion/transparency, RTL, scaling, one/two monitors, lid state, AC/battery, encrypted/unencrypted, account and accessibility variants. Measure durations and motion from frames; preserve unknown as null. No Apple assets bundled. Do not expose password length in event logs, credentials, disk keys or private lock notifications.

## State model / نموذج مستقل
Boot: OFF -> FIRMWARE -> OS_BOOT -> DISK_AUTH (optional) -> GREETER -> AUTHENTICATING -> SESSION_STARTING -> DESKTOP_READY. Failure -> native diagnostic or secure authentication retry. Bootloader recovery stays accessible. No timeout converts a pending state to ready.
Session: ACTIVE -> LOCKING -> LOCKED -> AUTHENTICATING -> ACTIVE only on verified authentication and matching session generation; stale auth callbacks do not unlock a different session. Display off/on is orthogonal. Sleep: REQUESTED -> AUTHORIZED -> PREPARING -> SUSPENDED -> RESUMING -> DISPLAY_READY -> AUTHENTICATED_READY when required. Observation missing stays unknown. A wake signal is not a desktop-ready signal.
End session: REQUEST -> CONFIRM_OR_POLICY -> APP_SAVE/VETO -> AUTHORIZATION -> BACKEND_ACCEPTED -> OBSERVED_TERMINATION. Cancel before dispatch, or report late cancellation unavailable. Never synthesize permission success or bypass backend inhibitors. UI sends typed action once per generation; backend receives idempotency key where supported. Reconcile after daemon reconnect rather than replaying destructive requests.

## Linux implementation ownership
Keep firmware and signed boot chain untouched. Pin installed kernel, bootloader, Plymouth, dracut, GDM, GNOME Shell, Mutter, systemd, UPower and actual power profile service versions before selecting interfaces. Plymouth theme is not a GDM extension; use supported packages and version-specific adapters, no editing generated initramfs or distribution assets in place without backup and tested recovery. Separate privileged provisioning from runtime. Secure authentication remains PAM/cryptsetup, not a cosmetic UI's password handler. Session action calls use supported authorization pathways; probe logind capabilities and inhibitor state. One lid/key policy owner; no independent extension plus daemon racing the same event. Use signals and initial snapshots; reconnect and re-read state on service owner changes. No untrusted shell commands or polkit weakening.

### Resource and energy
Record stock Fedora and customized Fedora on the same hardware, separate cold/warm, AC/battery, fixed brightness/refresh/network and GPU workload; minimum five repetitions. Measure boot stages with external observation and systemd-analyze (OS stages only), frame captures, monotonic session timings with clock domain stated; systemd-analyze does not include all firmware or authentication time. Idle settles for 5 minutes, then sample 10 minutes; count background work, wakeups, PSS and system available memory, swap/PSI, CPU distribution and GPU state. On battery log energy change (Wh), duration and average W with uncertainty and state of charge; short readings are noisy. Sleep drain uses elapsed hours, battery energy change and actual sleep mode; external power meter where appropriate. No battery-life claim from CPU utilization alone. Mac memory pressure and Linux PSI/PSS are different observables, not directly equal.
Provisional user-facing goals: whole-system idle used-memory target 800 MiB (define as MemTotal minus MemAvailable; report cache, kernel and services separately); additional customization PSS budget 100 MiB, idle CPU <=1% of total logical capacity over the declared interval; report deviations rather than disabling protection or accessibility. These are Linux design targets, not measurements or promises. Prefer idle event-driven operation, static fallback for expensive effects, preserve responsive secure interaction. On hybrid laptops test integrated-GPU daily session and discrete runtime idle; no unverified offload or fan policy. Firmware thermal protection remains authoritative.

### Diagnostics and rollback
Read-only probes: rpm -q kernel systemd gdm gnome-shell mutter plymouth upower; loginctl session-status; systemd-analyze time; systemd-inhibit --list; upower --dump; cat /sys/power/mem_sleep /proc/meminfo /proc/pressure/memory (if present); inspect /sys/bus/pci/devices/*/power/runtime_status only when authorized. Record missing tools as unavailable. No secrets or raw personal notifications in traces. Maintain original signed boot entry, package manifests, stock theme/greeter and recovery boot; validate rollback in VM then on target with explicit authorization. Failed theme falls back; failed auth remains locked; failed backend request remains actionable, never forces shutdown.

## Candidate coverage
- `cold-boot` → `hw.boot` — firmware/bootloader/initramfs/Plymouth
- `boot-options` → `hw.boot` — firmware/bootloader
- `startup-audio` → `sound.startup-chime` — platform audio; optional
- `disk-unlock` → `security.filevault` — cryptsetup/initramfs
- `login` → `shell.login-screen` — GDM/PAM
- `login-accessibility` → `shell.login-screen` — GDM accessibility
- `wrong-credential` → `shell.login-screen` — PAM
- `lock` → `shell.lock-screen` — GNOME Shell session lock
- `unlock` → `shell.lock-screen` — PAM/authorized session
- `screen-off` → `service.power-management` — GNOME power owner
- `idle-saver` → `shell.screen-saver` — shell idle policy
- `switch-user` → `shell.login-screen` — GDM/logind
- `logout` → `service.login-items` — session manager
- `sleep` → `hw.sleep` — logind/kernel
- `wake` → `hw.wake` — kernel/logind/shell
- `lid-event` → `hw.lid` — single detected lid owner
- `battery` → `hw.battery-management` — UPower
- `charge` → `hw.charging` — UPower/platform
- `profile` → `hw.power-modes` — detected profile service
- `low-battery` → `edge.low-battery` — power owner
- `thermal` → `hw.thermal-management` — firmware/kernel
- `fan` → `hw.fan-behavior` — firmware/kernel
- `restart` → `hw.restart` — session manager/logind
- `poweroff` → `hw.shutdown` — session manager/logind
- `recovery` → `security.recovery-environment` — Fedora recovery
- `restore` → `window.restoration` — cooperating applications
- `memory` → `app.activity-monitor` — procfs/PSI
- `gpu-idle` → `service.power-management` — kernel runtime PM
- `secure-boot` → `security.secure-boot` — UEFI/bootloader
- `update-reboot` → `security.system-updates` — distribution update owner

## Proposed fixtures (not executed)
| ID | Capability | Protocol |
|---|---|---|
| B01 | cold-boot | Power off fully; record power event, first visible frame, firmware handoff, splash, greeter, authenticated ready; five cold runs; no progress inferred. |
| B02 | boot-options | Enter documented startup options on reference; compare only equivalent selection/recovery affordances; do not change default disk. |
| B03 | startup-audio | Compare enabled/disabled audio, headphones, muted and unavailable audio hardware; log onset separately. |
| B04 | disk-unlock | With encryption enabled, observe distinct pre-session authentication and greeter; reject invalid credential; do not log secrets. |
| B05 | cold-boot | Boot with missing network and slow disk; preserve actionable diagnostics and recovery path. |
| B06 | secure-boot | Read-only verify signed boot chain remains unchanged before/after styling; do not disable Secure Boot. |
| B07 | cold-boot | External display and different scales; observe blank frames, handoff flash, logo placement and real progress availability. |
| L01 | login | Observe normal login, name/list modes when available, password input, focus and Return; record first interactive desktop. |
| L02 | wrong-credential | Wrong credential then valid credential; verify failure remains at authentication surface. |
| L03 | login-accessibility | Keyboard-only login, high contrast, screen reader, reduced motion and Arabic keyboard; no inaccessible fallback. |
| L04 | switch-user | Two accounts; switch without ending first session; no cross-session content disclosure. |
| L05 | lock | Lock with active video, notifications and open private window; ensure capture/input blocked behind lock. |
| L06 | unlock | Failed unlock, successful unlock, optional biometric unavailable; no simulated authentication. |
| L07 | lock | Disconnect external display and connect new display while locked; no unsecured frame. |
| L08 | idle-saver | Idle timeout, explicit lock and saver transition; separately record display-off and authentication policy. |
| L09 | unlock | Wake with expired authentication policy and with grace period where configured; reference outcomes depend on settings. |
| L10 | login | Check automatic login only on permitted test configuration; distinguish from post-lock authentication. |
| S01 | sleep | Request sleep from menu with AC and battery; record requested, prepared and observed suspended states. |
| S02 | wake | Wake with lid, keyboard or power button only if supported; measure first frame and authenticated readiness separately. |
| S03 | lid-event | Close lid undocked, docked and with external display; identify policy owner and actual state. |
| S04 | sleep | With a controlled blocking inhibitor, report denial; never silently force suspend. |
| S05 | sleep | With delay inhibitor, verify finite deadline and release; no indefinite spinner. |
| S06 | wake | Repeated suspend/resume with Wi-Fi, Bluetooth and audio; confirm device recovery separately from screen readiness. |
| S07 | wake | Simulated backend error or stale resume signal; preserve lock and show recovery; no false ready state. |
| S08 | sleep | Identify available kernel sleep mode; compare energy only within declared mode and conditions. |
| P01 | battery | Compare percentage, charging status and time estimate; unavailable estimate remains unknown. |
| P02 | charge | AC attach/detach; verify state changes without permanent polling. |
| P03 | profile | Request available profile; backend rejects or changes profile; UI displays confirmed state. |
| P04 | low-battery | Use simulated low/critical battery events; no real deep discharge required. |
| P05 | thermal | Run a bounded workload; log thermal throttling and policy; stop on unsafe temperature. |
| P06 | gpu-idle | Compare idle integrated-only and discrete GPU active sessions; check actual runtime status without forced PCI writes. |
| P07 | memory | Record system available memory, process PSS, swap, pressure and cache over 10 minutes after settling. |
| P08 | memory | Repeat fixed workload with and without customization; compare responsiveness and pressure, not RSS sum. |
| P09 | fan | Record fan observation if exposed; missing sensor stays unknown; never override firmware thermal safety. |
| E01 | logout | Open unsaved test document; request logout; cancel and confirm paths separately. |
| E02 | restart | Restart through ordinary menu; separate authorization, app veto, shutdown initiation and subsequent boot. |
| E03 | poweroff | Power off after saving; verify final frame and actual powered-off state with external observation. |
| E04 | poweroff | Simulated duplicate power request; one transaction only; stale response ignored. |
| E05 | restore | Restart with restore enabled/disabled and unavailable file; do not invent restoration of unsupported apps. |
| E06 | update-reboot | Observe update-requested reboot without interrupting update; no fabricated progress. |
| E07 | recovery | Verify documented recovery entry and exit in disposable VM/reference device; no destructive operation. |
| E08 | logout | Multiple sessions and unauthorized shutdown request; keep backend authentication/inhibitors authoritative. |

## Acceptance
All 30 capability bindings and measured reference values remain null. Capture build, hardware, display, policy, timestamps, repetitions, uncertainty and digest; compare preregistered thresholds separately for geometry, event traces, resources and availability. Negative paths and rollback required. Synthetic tests are not authentication, sleep, firmware, energy or visual tests. Independent review pending. Continue display/hardware integration and remaining applications after CI; empirical G27-05 remains open.
