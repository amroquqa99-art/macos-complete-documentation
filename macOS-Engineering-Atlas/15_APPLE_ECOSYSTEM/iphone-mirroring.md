# `ecosystem.iphone-mirroring` — iPhone Mirroring

**السلوك الموثّق / Documented behavior.** يتفاعل Mac مع iPhone مقفل قريب. Apple تذكر شروط الحساب والاتصال والمنطقة، وعدم تزامن الاستخدام مع AirPlay أو Sidecar. / Requires a nearby locked iPhone and documented account, radio and regional eligibility.

**رصد مرجعي / Reference fixture.** قارن حالة مؤهلة وفشل شرط واحد كفتح قفل الهاتف، واستخدم حساب اختبار. / Vary one prerequisite and record the surfaced result.

**الأدلة / Evidence:** `ecosystem.mirroring`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-resize`: macOS 27 supports resizing the iPhone Mirroring window for compatible iOS 27 devices/apps. Some apps adapt their layouts; others scale. App sizes can be remembered per app. View presets can restore iPhone size or choose actual/zoomed sizes.
- `g27-22.iphone-mirroring-eligibility`: The iPhone must be nearby and locked, both devices need Wi-Fi/Bluetooth and the same Apple Account, and the published proximity limit is 10 m. General feature support and the newer resizing capability have different OS/model requirements.
- `g27-22.iphone-mirroring-exclusions`: The mirrored session does not expose iPhone camera or microphone. Some Continuity features, including Continuity Camera and AirPlay, are unavailable on the Mac while iPhone Mirroring is active; DRM providers may separately restrict video playback.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-window-presets`: The View menu offers iPhone Size, Actual Size, Zoom In and Zoom Out; keyboard shortcuts include Command-plus, Command-minus and Command-0 for size presets, with Command-9 returning to iPhone Size. Apps can reopen at their last resized size.
- `g27-22.iphone-mirroring-notifications-distance`: Interactive iPhone Mirroring requires the iPhone nearby and locked. Mirrored iPhone notifications can still appear when the iPhone is not nearby, provided the iPhone is powered on; notification mirroring is a separate service state.
- `g27-22.iphone-mirroring-multiple-devices`: A Mac can be configured with more than one iPhone for Mirroring, but only one iPhone can be connected at a time. Device selection is a separate setting from notification permissions.
- `g27-22.iphone-mirroring-region-gate`: Apple's current support guide states that iPhone Mirroring is unavailable in the European Union at the time of publication and that VPN configurations blocking local networking can interfere. Region availability is mutable and must be rechecked at deployment time.
- `g27-22.iphone-mirroring-indirect-input-event-types`: iPhone Mirroring maps Mac trackpad/mouse interaction to iPad-style indirect input: scroll uses UIEvent.EventType.scroll and pinch/rotate use UIEvent.EventType.transform. Trackpad/Magic Mouse scroll is continuous; a physical scroll-wheel mouse produces discrete scroll events.
- `g27-22.iphone-mirroring-indirect-input-gestures`: Apps must support indirect input. Apple documents UIApplicationSupportsIndirectInputEvents and built-in UIPinchGestureRecognizer, UIRotationGestureRecognizer and UIPanGestureRecognizer with allowedScrollTypesMask for continuous trackpad versus discrete wheel input.
- `g27-22.iphone-mirroring-custom-sheet-popover`: Custom sheets and popovers may not dismiss correctly with trackpad or mouse scrolling. Prefer system UISheetPresentationController or SwiftUI sheet; custom UIPanGestureRecognizer implementations should set allowedScrollTypesMask to .continuous or .all as appropriate.
- `g27-22.iphone-mirroring-game-pointer`: Pointer events introduced for indirect input do not support ordinary responder-based delivery for games. Apple directs game developers to Game Controller and GCMouse for pointer support rather than relying only on gesture recognizers.
- `g27-22.iphone-mirroring-biometric-companion`: The iPhone's Face ID and Touch ID sensors are not accessible from the Mac Mirroring session. Apps that need biometric-gated actions should use companion-device authentication policies or companion-enabled Keychain access rather than assuming the iPhone sensor is forwarded.
- `g27-22.iphone-mirroring-drag-drop`: Supported apps can transfer files, photos and videos between Mac and iPhone by dragging into or out of the Mirroring window. This is an app-supported transfer path, not a guarantee that every app exposes arbitrary filesystem access.
- `g27-22.iphone-mirroring-app-adaptivity`: iOS 27 apps running in resizable iPhone Mirroring environments must adapt to changing scene bounds. Do not hard-code portrait orientation, device idiom or UIScreen.main as the scene's active display; use scene/window geometry, size classes and current traits.
- `g27-22.iphone-mirroring-setup-authentication`: First connection may require the iPhone passcode and Trust This Computer/Allow accessory prompts. The user chooses Ask Every Time or Authenticate Automatically; notification permission is a separate opt-in.
- `g27-22.iphone-mirroring-live-activities`: Live Activities from iPhone appear in the Mac menu bar; selecting one can open the related app in iPhone Mirroring. Live Activities require macOS Tahoe 26 or later, while basic iPhone Mirroring begins at macOS Sequoia 15.
- `g27-22.ios27-mirroring-release-regressions`: Apple's iOS 27 release notes record resolved Mirroring issues involving resize after Home, app restart/freeze and iPhone Mini resizing. Treat these as point-release QA history, not current 27.2.1 defects unless reproduced on that exact build.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
