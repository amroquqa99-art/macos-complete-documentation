# L08/L09 component work ledger — 2026-11-30

Derived from components.csv and relations.csv on the branch based on b6e0d744c8fa4f375d5ff879858d5976378b7d5d, including L08ad–L08aj additions. Evidence-edge counts are discovery signals only, not coverage percentages. All rows remain open pending claim-by-claim audit, completeness and scoped acceptance. A later run must reconcile new candidates with the catalog and refresh this ledger, rather than declaring completion from counts.

Acceptance per component: version-scoped source review; behavior, controls, states, error paths, settings, shortcuts, accessibility where applicable; architecture/dependencies and independent Linux translation boundaries; reference fixtures and executed available tests; explicit blockers and unresolved conflicts; review with CI and no fabricated observations. L08 includes native applications; L09 includes architecture, files, services and cross-cutting subsystem dependencies. Overlap with earlier phases does not certify depth. Reference Mac measurement and independent reviewer are currently unavailable; keep these gates open.

| Phase | Component ID | Evidence edges (snapshot) | State | Record |
|---|---|---:|---|---|
| L09 | arch.darwin | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/darwin.md |
| L09 | arch.xnu | 5 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/xnu.md |
| L09 | arch.mach | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/mach.md |
| L09 | arch.bsd | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/bsd.md |
| L09 | arch.i-o-kit | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/i-o-kit.md |
| L09 | arch.process-lifecycle | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/process-lifecycle.md |
| L09 | arch.virtual-memory | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/virtual-memory.md |
| L09 | arch.cpu-scheduling | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/cpu-scheduling.md |
| L09 | arch.gpu-scheduling | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/gpu-scheduling.md |
| L09 | arch.ipc | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/ipc.md |
| L09 | arch.xpc | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/xpc.md |
| L09 | arch.appkit | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/appkit.md |
| L09 | arch.swiftui | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/swiftui.md |
| L09 | arch.foundation | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/foundation.md |
| L09 | arch.core-foundation | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-foundation.md |
| L09 | arch.core-graphics | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-graphics.md |
| L09 | arch.core-animation | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-animation.md |
| L09 | arch.core-image | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-image.md |
| L09 | arch.metal | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/metal.md |
| L09 | arch.windowserver | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/windowserver.md |
| L09 | arch.quartz | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/quartz.md |
| L09 | arch.core-text | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-text.md |
| L09 | arch.core-audio | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-audio.md |
| L09 | arch.core-media | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/core-media.md |
| L09 | arch.driverkit | 1 | initial inventory; deepen and audit | 04_SYSTEM_ARCHITECTURE/driverkit.md |
| L09 | arch.mach-o | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/mach-o.md |
| L09 | arch.dyld | 2 | evidence present; audit/depth pending | 04_SYSTEM_ARCHITECTURE/dyld.md |
| L09 | input.keyboard | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/keyboard.md |
| L09 | input.mouse | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/mouse.md |
| L09 | input.trackpad | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/trackpad.md |
| L09 | input.multi-touch | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/multi-touch.md |
| L09 | input.force-touch | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/force-touch.md |
| L09 | input.haptic-feedback | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/haptic-feedback.md |
| L09 | input.pointer-acceleration | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/pointer-acceleration.md |
| L09 | input.scroll-direction | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/scroll-direction.md |
| L09 | input.momentum-scrolling | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/momentum-scrolling.md |
| L09 | input.gesture-thresholds | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/gesture-thresholds.md |
| L09 | input.keyboard-shortcuts | 3 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/keyboard-shortcuts.md |
| L09 | input.modifier-keys | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/modifier-keys.md |
| L09 | input.drag-and-drop | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/drag-and-drop.md |
| L09 | input.text-selection | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/text-selection.md |
| L09 | input.clipboard | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/clipboard.md |
| L09 | input.double-click | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/double-click.md |
| L09 | input.long-press | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/long-press.md |
| L09 | input.secondary-click | 3 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/secondary-click.md |
| L09 | input.voice-control | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/voice-control.md |
| L09 | input.dictation | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/dictation.md |
| L09 | input.input-sources | 1 | initial inventory; deepen and audit | 09_INPUT_AND_GESTURES/input-sources.md |
| L09 | input.accessibility-input | 2 | evidence present; audit/depth pending | 09_INPUT_AND_GESTURES/accessibility-input.md |
| L08 | app.finder | 27 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/finder.md |
| L08 | app.safari | 53 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/safari.md |
| L08 | app.preview | 36 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/preview.md |
| L08 | app.notes | 38 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/notes.md |
| L08 | app.reminders | 33 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/reminders.md |
| L08 | app.calendar | 43 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/calendar.md |
| L08 | app.mail | 37 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/mail.md |
| L08 | app.messages | 50 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/messages.md |
| L08 | app.facetime | 34 | partial; two scoped research batches, review and capture pending | 10_NATIVE_APPLICATIONS/facetime.md |
| L08 | app.photos | 50 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/photos.md |
| L08 | app.music | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/music.md |
| L08 | app.tv | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/tv.md |
| L08 | app.podcasts | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/podcasts.md |
| L08 | app.books | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/books.md |
| L08 | app.maps | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/maps.md |
| L08 | app.contacts | 35 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/contacts.md |
| L08 | app.calculator | 11 | partial; indexed guide review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/calculator.md |
| L08 | app.clock | 8 | partial; indexed guide review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/clock.md |
| L08 | app.weather | 9 | partial; indexed guide review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/weather.md |
| L08 | app.freeform | 8 | partial; source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/freeform.md |
| L08 | app.journal | 4 | partial; source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/journal.md |
| L08 | app.terminal | 15 | partial; source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/terminal.md |
| L08 | app.activity-monitor | 10 | partial; scoped source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/activity-monitor.md |
| L08 | app.disk-utility | 8 | partial; scoped source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/disk-utility.md |
| L08 | app.console | 5 | partial; scoped source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/console.md |
| L08 | app.migration-assistant | 9 | partial; scoped source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/migration-assistant.md |
| L08 | app.time-machine | 13 | partial; scoped source review and fixtures, empirical gates open | 10_NATIVE_APPLICATIONS/time-machine.md |
| L08 | app.screenshot | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/screenshot.md |
| L08 | app.quicktime-player | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/quicktime-player.md |
| L08 | app.textedit | 31 | evidence present; audit/depth pending | 10_NATIVE_APPLICATIONS/textedit.md |
| L08 | app.automator | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/automator.md |
| L08 | app.shortcuts | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/shortcuts.md |
| L08 | app.voice-memos | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/voice-memos.md |
| L08 | app.passwords | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/passwords.md |
| L08 | app.app-store | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/app-store.md |
| L08 | app.system-settings | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/system-settings.md |
| L08 | app.font-book | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/font-book.md |
| L08 | app.keychain-access | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/keychain-access.md |
| L08 | app.digital-color-meter | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/digital-color-meter.md |
| L08 | app.audio-midi-setup | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/audio-midi-setup.md |
| L08 | app.chess | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/chess.md |
| L08 | app.dictionary | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/dictionary.md |
| L08 | app.home | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/home.md |
| L08 | app.image-capture | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/image-capture.md |
| L08 | app.photo-booth | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/photo-booth.md |
| L08 | app.stocks | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/stocks.md |
| L08 | app.news | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/news.md |
| L08 | app.games | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/games.md |
| L08 | app.find-my | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/find-my.md |
| L08 | app.tips | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/tips.md |
| L08 | app.siri | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/siri.md |
| L08 | app.image-playground | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/image-playground.md |
| L08 | app.colorsync-utility | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/colorsync-utility.md |
| L08 | app.grapher | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/grapher.md |
| L08 | app.script-editor | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/script-editor.md |
| L08 | app.system-information | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/system-information.md |
| L08 | app.wireless-diagnostics | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/wireless-diagnostics.md |
| L08 | app.screen-sharing | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/screen-sharing.md |
| L08 | app.bluetooth-file-exchange | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/bluetooth-file-exchange.md |
| L08 | app.voiceover-utility | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/voiceover-utility.md |
| L08 | app.feedback-assistant | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/feedback-assistant.md |
| L08 | app.print-center | 1 | initial inventory; deepen and audit | 10_NATIVE_APPLICATIONS/print-center.md |
| L09 | fs.apfs | 3 | evidence present; audit/depth pending | 11_FILE_SYSTEM/apfs.md |
| L09 | fs.hierarchy | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/hierarchy.md |
| L09 | fs.permissions | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/permissions.md |
| L09 | fs.metadata | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/metadata.md |
| L09 | fs.extended-attributes | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/extended-attributes.md |
| L09 | fs.tags | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/tags.md |
| L09 | fs.finder-search | 3 | evidence present; audit/depth pending | 11_FILE_SYSTEM/finder-search.md |
| L09 | fs.spotlight-indexing | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/spotlight-indexing.md |
| L09 | fs.quick-look | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/quick-look.md |
| L09 | fs.file-previews | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/file-previews.md |
| L09 | fs.file-associations | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/file-associations.md |
| L09 | fs.trash | 3 | evidence present; audit/depth pending | 11_FILE_SYSTEM/trash.md |
| L09 | fs.aliases | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/aliases.md |
| L09 | fs.symbolic-links | 1 | initial inventory; deepen and audit | 11_FILE_SYSTEM/symbolic-links.md |
| L09 | fs.copy | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/copy.md |
| L09 | fs.move | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/move.md |
| L09 | fs.conflicts | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/conflicts.md |
| L09 | fs.packages | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/packages.md |
| L09 | fs.bundles | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/bundles.md |
| L09 | fs.dmg | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/dmg.md |
| L09 | fs.pkg | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/pkg.md |
| L09 | fs.snapshots | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/snapshots.md |
| L09 | fs.backup | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/backup.md |
| L09 | fs.recovery | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/recovery.md |
| L09 | fs.external-storage | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/external-storage.md |
| L09 | fs.icloud-drive | 2 | evidence present; audit/depth pending | 11_FILE_SYSTEM/icloud-drive.md |
| L09 | service.launchd | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/launchd.md |
| L09 | service.daemons | 3 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/daemons.md |
| L09 | service.agents | 1 | initial inventory; deepen and audit | 12_SYSTEM_SERVICES/agents.md |
| L09 | service.launch-services | 3 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/launch-services.md |
| L09 | service.user-notifications | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/user-notifications.md |
| L09 | service.background-tasks | 1 | initial inventory; deepen and audit | 12_SYSTEM_SERVICES/background-tasks.md |
| L09 | service.login-items | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/login-items.md |
| L09 | service.printing | 1 | initial inventory; deepen and audit | 12_SYSTEM_SERVICES/printing.md |
| L09 | service.screen-sharing | 1 | initial inventory; deepen and audit | 12_SYSTEM_SERVICES/screen-sharing.md |
| L09 | service.software-update | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/software-update.md |
| L09 | service.network-configuration | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/network-configuration.md |
| L09 | service.time-synchronization | 2 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/time-synchronization.md |
| L09 | service.power-management | 3 | evidence present; audit/depth pending | 12_SYSTEM_SERVICES/power-management.md |
| L09 | hw.boot | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/boot.md |
| L09 | hw.sleep | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/sleep.md |
| L09 | hw.wake | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/wake.md |
| L09 | hw.shutdown | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/shutdown.md |
| L09 | hw.restart | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/restart.md |
| L09 | hw.battery-management | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/battery-management.md |
| L09 | hw.thermal-management | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/thermal-management.md |
| L09 | hw.fan-behavior | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/fan-behavior.md |
| L09 | hw.power-modes | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/power-modes.md |
| L09 | hw.display-scaling | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/display-scaling.md |
| L09 | hw.retina-rendering | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/retina-rendering.md |
| L09 | hw.hdr | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/hdr.md |
| L09 | hw.true-tone | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/true-tone.md |
| L09 | hw.night-shift | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/night-shift.md |
| L09 | hw.adaptive-refresh-rate | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/adaptive-refresh-rate.md |
| L09 | hw.external-displays | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/external-displays.md |
| L09 | hw.bluetooth | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/bluetooth.md |
| L09 | hw.wi-fi | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/wi-fi.md |
| L09 | hw.audio-devices | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/audio-devices.md |
| L09 | hw.microphone | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/microphone.md |
| L09 | hw.camera | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/camera.md |
| L09 | hw.touch-id | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/touch-id.md |
| L09 | hw.notch-aware-layout | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/notch-aware-layout.md |
| L09 | hw.keyboard-backlight | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/keyboard-backlight.md |
| L09 | hw.charging | 1 | initial inventory; deepen and audit | 13_HARDWARE_INTEGRATION/charging.md |
| L09 | hw.lid | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/lid.md |
| L09 | hw.device-connection | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/device-connection.md |
| L09 | hw.device-disconnection | 2 | evidence present; audit/depth pending | 13_HARDWARE_INTEGRATION/device-disconnection.md |
| L09 | security.secure-boot | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/secure-boot.md |
| L09 | security.filevault | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/filevault.md |
| L09 | security.gatekeeper | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/gatekeeper.md |
| L09 | security.xprotect | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/xprotect.md |
| L09 | security.sip | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/sip.md |
| L09 | security.app-sandbox | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/app-sandbox.md |
| L09 | security.tcc | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/tcc.md |
| L09 | security.keychain | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/keychain.md |
| L09 | security.code-signing | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/code-signing.md |
| L09 | security.notarization | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/notarization.md |
| L09 | security.secure-enclave | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/secure-enclave.md |
| L09 | security.app-permissions | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/app-permissions.md |
| L09 | security.privacy-indicators | 1 | initial inventory; deepen and audit | 14_SECURITY_AND_PRIVACY/privacy-indicators.md |
| L09 | security.authentication-dialogs | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/authentication-dialogs.md |
| L09 | security.system-updates | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/system-updates.md |
| L09 | security.recovery-environment | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/recovery-environment.md |
| L09 | security.signed-system-volume | 2 | evidence present; audit/depth pending | 14_SECURITY_AND_PRIVACY/signed-system-volume.md |
| L09 | ecosystem.continuity | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/continuity.md |
| L09 | ecosystem.handoff | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/handoff.md |
| L09 | ecosystem.universal-clipboard | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/universal-clipboard.md |
| L09 | ecosystem.airdrop | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/airdrop.md |
| L09 | ecosystem.airplay | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/airplay.md |
| L09 | ecosystem.sidecar | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/sidecar.md |
| L09 | ecosystem.universal-control | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/universal-control.md |
| L09 | ecosystem.iphone-mirroring | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/iphone-mirroring.md |
| L09 | ecosystem.continuity-camera | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/continuity-camera.md |
| L09 | ecosystem.instant-hotspot | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/instant-hotspot.md |
| L09 | ecosystem.icloud | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/icloud.md |
| L09 | ecosystem.apple-account | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/apple-account.md |
| L09 | ecosystem.find-my | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/find-my.md |
| L09 | ecosystem.siri | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/siri.md |
| L09 | ecosystem.apple-intelligence | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/apple-intelligence.md |
| L09 | ecosystem.writing-tools | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/writing-tools.md |
| L09 | ecosystem.notification-intelligence | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/notification-intelligence.md |
| L09 | ecosystem.visual-intelligence | 1 | initial inventory; deepen and audit | 15_APPLE_ECOSYSTEM/visual-intelligence.md |
| L09 | ecosystem.private-cloud-compute | 2 | evidence present; audit/depth pending | 15_APPLE_ECOSYSTEM/private-cloud-compute.md |
| L09 | sound.startup-chime | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/startup-chime.md |
| L09 | sound.alert-sounds | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/alert-sounds.md |
| L09 | sound.volume-feedback | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/volume-feedback.md |
| L09 | sound.trash-sound | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/trash-sound.md |
| L09 | sound.notifications | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/notifications.md |
| L09 | sound.device-audio-routing | 1 | initial inventory; deepen and audit | 17_SOUND_DESIGN/device-audio-routing.md |
| L09 | sound.accessibility-audio | 2 | evidence present; audit/depth pending | 17_SOUND_DESIGN/accessibility-audio.md |
