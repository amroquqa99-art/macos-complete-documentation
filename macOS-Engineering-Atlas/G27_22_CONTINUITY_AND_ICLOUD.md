# G27-22 — Continuity, cross-device behavior and iCloud

**Baseline:** macOS 27.2.1 · build `26B131` · checked 2026-12-01. This round extends Apple ecosystem and file-system records; it does not claim to have captured or measured a native Mac.

## Why these features must not be collapsed into one subsystem

Continuity is a family name, not one protocol or one eligibility bit. Keep identity, network reachability, permission, app support, local state and service availability separate:

| Feature | What crosses the boundary | What it is not |
|---|---|---|
| Handoff | An app-published activity another device can resume | Remote desktop or file synchronization |
| Universal Clipboard | Short-lived copied text/media | Persistent shared clipboard history or general file sync |
| AirDrop | An encrypted, user-consented discrete transfer | A continuously synchronized folder |
| iCloud Drive | Persistent cloud-backed files and collaboration | Guaranteed local availability or an instant LAN copy |
| Universal Control | Pointer, keyboard and drag/drop across independent devices | Screen mirroring |
| Sidecar | Mac desktop extended or mirrored onto an iPad | Native iPad app control through Universal Control |
| iPhone Mirroring | Interactive iPhone session in a Mac window | Sidecar or general-purpose remote phone administration |
| Continuity Camera | Camera/microphone stream or photo/scan insertion | One single camera mode |
| AirPlay | Audio/video/screen stream to an authorized receiver | Universal Control or AirDrop |
| Instant Hotspot | Network access through an eligible cellular device | Wi-Fi password sharing |
| Auto Unlock | Convenience unlock using an eligible Apple Watch | Replacement for local account security or FileVault |

## Published compatibility floor

The following is Apple's published minimum compatibility matrix, not a claim that every feature works on every Mac in every region. Device generation, account, app, radio, region and carrier gates still apply. Source: [Apple's Continuity requirements matrix](https://support.apple.com/en-gb/108046).

| Feature | Published Mac floor / model scope | Peer-device floor | Additional gates |
|---|---|---|---|
| Handoff | OS X Yosemite 10.10; MacBook 2015+, Mac Pro 2013+, other Macs 2012+ | iOS 8+ / iPadOS | Same account, Wi-Fi/Bluetooth, nearby, app supports activity |
| Universal Clipboard | macOS Sierra 10.12; Mac Pro 2013+, other Macs 2012+ | iOS 10+ / iPadOS | Same account, Wi-Fi, Bluetooth, Handoff; whole-file Mac-to-Mac copy needs High Sierra 10.13+ |
| Universal Control | macOS Monterey 12.4; iMac/iMac Pro 2017+, 27-inch Retina 5K iMac Late 2015, other Macs 2016+ except 13-inch MacBook Air 2017 | iPadOS 15.4+; iPad Pro all, iPad 6+, Air 3+, mini 5+ | Same account, Wi-Fi/Bluetooth/Handoff, 2FA, within 10 m, awake/unlocked |
| Sidecar | macOS Catalina 10.15; MacBook Air 2018+, 27-inch 5K iMac Late 2015, other Macs 2016+ | iPadOS 13+; iPad Pro all, iPad 6+, Air 3+, mini 5+ | Same account; wireless needs Wi-Fi/Bluetooth/Handoff; USB needs trust |
| Continuity Camera — webcam | macOS Ventura 13+; all Mac models | iOS 16+; iPhone XR+ | Same account, Wi-Fi/Bluetooth, proximity; wireless or trusted USB |
| Continuity Camera — photo/scan | macOS Mojave 10.14+; MacBook 2015+, Mac Pro 2013+, other Macs 2012+ | iOS 12+; iPhone/iPad all models | Compatible app supports capture/scan |
| iPhone Mirroring | macOS Sequoia 15+; Apple silicon or T2 Mac | iOS 18+ | Same account, Wi-Fi/Bluetooth, proximity, locked phone and feature eligibility |
| AirPlay to Mac | macOS Monterey 12+; iMac Pro, Mac mini 2020+, other Macs 2018+ | iOS 14+ / iPadOS 14+ | Same network; AirPlay Receiver enabled; access policy and optional password |
| Auto Unlock | macOS High Sierra 10.13+; Apple Watch Series 2 and earlier can use macOS Sierra 10.12+; MacBook Pro late 2013+, other Macs 2013+ | Apple Watch all models; watchOS 3+ | Same account, 2FA, Wi-Fi/Bluetooth, Watch passcode, worn/unlocked; administrator-password approval requires watchOS 6+ and macOS Catalina 10.15+ |
| Instant Hotspot | OS X Yosemite 10.10+; MacBook 2015+, Mac Pro 2013+, other Macs 2012+ | iOS 8.1+ provider; iPhone 5+, iPad Pro all, iPad 4+, iPad Air all, iPad mini all | Provider needs activated carrier plan with Personal Hotspot |

## Feature contracts and edge behavior

### Handoff
- The affordance appears at the Dock's right end when horizontal, or bottom when vertical. iPhone uses the App Switcher; iPad uses the Dock. `Command-Tab` can switch to the app carrying the activity.
- Handoff is an app-published activity contract. `NSUserActivity.isEligibleForHandoff`, expiration and explicit handoff errors matter; a shared account alone does not make an unsupported app handoff-capable.
- Measure publication, discovery, selection, continuation, expiry and failure separately.
- FaceTime call handoff has a higher floor than generic Handoff: iOS/iPadOS 16+ and macOS Ventura 13+.

### Universal Clipboard
- It behaves like ordinary copy/paste; it is not a dedicated persistent UI. Apple says copied content is available for a short time but does not publish a fixed duration.
- Text/images/media and whole-file Mac-to-Mac copy are not interchangeable payload classes. Test local paste, peer paste, file transfer and expiry separately.

### AirDrop
- Transfers are encrypted. The recipient can accept or decline. Both Wi-Fi and Bluetooth must be enabled; normal published proximity is 10 m.
- A shared Wi-Fi access point is not required, but the Wi-Fi and Bluetooth radios must remain enabled. A transfer may continue over the internet after initiation if devices leave Bluetooth/Wi-Fi range. Do not model loss of proximity as unconditional cancellation.
- Since macOS 26.2, a sender who is not in the receiver's contacts may need an AirDrop code. Successful approval remembers the person for 30 days; the receiver can revoke early with **Forget This Person** in Contacts > Other Known.
- Devices using the same Apple Account automatically accept and save. For other senders, item type and receiving app determine the destination; when AirDrop is open in Finder, its accept/decline prompt appears in Finder rather than Notification Center.
- Apple positions AirDrop for small selections. Use sync/iCloud for large or recurring collections. A macOS 27 review reports faster multi-image transfers, but publishes no controlled throughput figures.

### Universal Control
- Topology: one Mac plus up to two other nearby Mac/iPad devices. Every device keeps its own screen and apps; the pointer and keyboard move across boundaries and drag/drop can cross devices.
- Establishment requires eligible devices to be awake and unlocked. Published requirements include the same Apple Account, Wi-Fi, Bluetooth, Handoff, two-factor authentication and proximity. The supported Mac list includes the 27-inch Retina 5K iMac (Late 2015), a specific exception worth preserving.
- Keep three Advanced settings distinct: allow pointer/keyboard sharing, push through the display edge, and automatic reconnect. Sleep and explicit disconnect are lifecycle transitions, not cosmetic state.

### Sidecar
- Sidecar uses the iPad as an extended or mirrored Mac display. Universal Control leaves native iPad apps running on the iPad while sharing Mac input.
- macOS 27 with iPadOS 27 adds expanded direct finger interaction with Mac windows and menus on the iPad. This is a versioned input change; older Sidecar screenshots do not demonstrate it.
- Apple's TN3212 says gesture recognizers are the only way to receive direct Sidecar touch. AppKit does not send those touches through the responder chain, local/global event monitors, `NSApp` or `sendEvent`; keyboard and scroll-wheel paths remain separate.
- AppKit gathers candidate recognizers from the topmost hit-tested sibling up to the window at touch-began. A transparent overlay can block an underlying recognizer. Custom recognizers must handle cancellation and reach `ended`, `failed` or `cancelled`; a recognizer left active can block later activation. Recognizers that should yield to scrolling must opt into scroll cancellation.
- When a touch-capable Sidecar is connected, the macOS 27 touch-capability query may report true for all displays, not just the Sidecar display. For non-touch-native third-party frameworks, AppKit can emulate mouse input from tap/pan/long-press/pinch/rotation; `NSIsTouchNative` disables that emulation.
- Wireless and USB have different requirements. USB trust prompts, charging, wireless radio state, Pencil, touch and mirroring must be tested as separate axes.

### iPhone Mirroring
- The iPhone must be nearby and locked; both devices need Wi-Fi/Bluetooth and the same Apple Account. Published proximity is 10 m. General Mirroring eligibility and resizing have different OS/model requirements.
- macOS 27 supports resizing the Mirroring window for eligible iOS 27 devices/apps. Some apps reflow into wider layouts; others scale. Per-app sizes can persist. Test **iPhone Size**, **Actual Size**, and zoom/reset actions separately.
- Apple's current guide says resizing is not supported on iPhone 11, 12, 13 (any model) or iPhone SE (2nd/3rd generation); on those models the resize cursor scales the window rather than reflowing the app.
- **Developer contract (TN3210):** trackpad/mouse input maps to iPad-style indirect events (`UIEvent.EventType.scroll` and `.transform`). Trackpad/Magic Mouse scroll is continuous; a physical scroll-wheel mouse is discrete. UIKit apps should support indirect input and use the built-in pinch, rotation and pan recognizers with `allowedScrollTypesMask` as needed.
- Custom sheets/popovers must dismiss with trackpad and wheel scrolling; prefer system `UISheetPresentationController` / SwiftUI `sheet`. Games should use Game Controller / `GCMouse` for pointer input rather than assuming responder delivery.
- Face ID/Touch ID sensors on the iPhone are not accessible from the Mac Mirroring session. Apps that require biometric-gated actions should support companion authentication or an explicit fallback. Supported apps can drag/drop files, photos and videos between Mac and iPhone.
- iOS 27 scenes must adapt to resizable bounds. Avoid fixed orientation assumptions and `UIScreen.main` as a proxy for the active scene display; use scene/window geometry and traits.
- Camera and microphone are not exposed through Mirroring. Continuity Camera and AirPlay are unavailable on the Mac while Mirroring is active. Streaming-provider DRM policy can separately affect playback.
- Multiple iPhones can be configured for one Mac, but only one can be connected at a time. Initial setup includes **Ask Every Time** or **Authenticate Automatically**; Trust This Computer/Allow accessory prompts and notification opt-in are separate decisions.
- Mirrored notifications can continue to appear when the iPhone is no longer nearby if it remains powered on. Interactive Mirroring itself still needs the nearby, locked phone. Live Activities appear in the Mac menu bar and can open the related mirrored app.
- Region availability is a separate gate: Apple's current guide says Mirroring is unavailable in the European Union at publication time. A VPN that blocks local networking can also interfere; recheck regional policy at implementation time.

### Continuity Camera and AirPlay
- Continuity Camera includes at least two workflows: live webcam/microphone selection and app-initiated photo/scan insertion. Keep their permission, UI, lifecycle and compatibility gates distinct.
- Wireless camera use requires Wi-Fi/Bluetooth, the same account and proximity. USB may trigger **Trust This Computer?** and **Allow accessory to connect?**. Some microphone cases require the iPhone to be stationary in landscape with its screen off.
- AirPlay Receiver has its own on/off state, sender access policy (**Current User**, **Anyone on the Same Network**, **Everyone**) and optional password. Discovery is not authorization; authorization is not an active stream.

### iCloud Drive and sharing
- iCloud Drive requires the same Apple Account and **Sync this Mac**. A Finder item can be cloud-backed; its visible name is not proof that the full file is local. Finder exposes sync status.
- Enabling Desktop & Documents moves those folders into iCloud Drive. Third-party cloud tools that also manage those folders can interfere. Deletion on one signed-in device propagates; Recently Deleted retains items for 30 days.
- **Remove Download** frees local storage without deleting the cloud item. **Optimize Mac Storage** can remove older local copies when space is needed; do not invent a numeric eviction threshold.
- When quota is full, a new document can remain on the Mac and upload when space becomes available. iCloud storage is shared with Photos, device backups, Messages and other services.
- Collaboration permissions are separate: **Only Invited People** vs **Anyone with the Link**, **Can View Only** vs **Can Make Changes**, and whether participants can invite others. Stopping sharing revokes access to the shared source; an independently copied file can remain.

### Auto Unlock and Instant Hotspot
- Auto Unlock is a convenience path requiring a compatible Mac, the same Apple Account with 2FA, Wi-Fi/Bluetooth, a Watch passcode and a Watch that is worn and unlocked. Apple Watch Series 2 and earlier can use macOS Sierra 10.12+; administrator-password approval additionally requires watchOS 6+ and macOS Catalina 10.15+. It is not a substitute for local account security or FileVault.
- Instant Hotspot removes manual password entry only for an eligible provider device. It does not bypass the cellular carrier-plan requirement for Personal Hotspot.

## macOS 27 deltas versus inherited behavior

| Change | Version scope | Evidence strength |
|---|---|---|
| Expanded direct touch in Sidecar | macOS 27 + iPadOS 27 | Apple user guide and developer technote; exact 26B131 pixels unmeasured |
| Resizable iPhone Mirroring app windows and per-app size memory | macOS 27 + iOS 27 peer; model exclusions apply | Apple user guide plus independent review |
| Faster AirDrop multi-image transfers | Reported in macOS 27 review | Qualitative only; no benchmark numbers |
| AirDrop code and 30-day known-person state | Inherited macOS 26.2+ | Apple Support; not new to macOS 27.2.1 |

## Exact visual references

These are **reference links**, not calibrated 26B131 screenshots. Release scope is retained in the machine-readable registry.

- [Apple Handoff marketing image](https://www.apple.com/v/macos/continuity/i/images/overview/handoff__c0k3tk2pdrcm_large.jpg) — official, release/build unspecified.
- [Apple AirDrop marketing image](https://www.apple.com/v/macos/continuity/i/images/overview/airdrop__gjojbqtad0ia_large.jpg) — official, release/build unspecified.
- [Apple Continuity Camera hardware image](https://www.apple.com/v/macos/continuity/i/images/overview/continuity_camera_hw__fcfehzu72zmi_large.jpg) — official, release/build unspecified.
- [Apple Sidecar and Universal Control marketing image](https://www.apple.com/v/macos/continuity/i/images/overview/universal_control_sidecar__bflco3png3de_large.jpg) — official; demonstrates Sidecar with Apple Pencil, not macOS 27 finger touch.
- [Apple AirPlay marketing image](https://www.apple.com/v/macos/continuity/i/images/overview/airplay__q655q706p0iu_large.jpg) — official, release/build unspecified.
- [Apple Sidecar support hero](https://cdsassets.apple.com/live/7WUAS350/images/macos/sequoia/macos-sequoia-macbook-air-13in-ipados-18-ipad-pro-11in-sidecar-display-hero.png) — macOS 15/iPadOS 18; legacy visual only.
- [Apple iCloud settings screenshot](https://cdsassets.apple.com/live/7WUAS350/images/icloud/macos-tahoe-26-system-settings-apple-account-icloud-see-all.png) — macOS 26; navigation reference only.
- [macOS 27 Sidecar touch screenshot](https://images.macrumors.com/article-new/2026/06/macos-sidecar.jpg) — independent release-era image; exact point build unknown.
- [macOS 27 iPhone Mirroring screenshot](https://images.macrumors.com/article-new/2026/01/iphone-mirroring-blue.jpg) — independent release-era image; exact point build unknown.
- [Apple AirDrop support illustration](https://help.apple.com/assets/693899389D19086B5004838C/69389944B6DF764AE804D048/en_US/135f5cc6115c8e76af0d2cb9aa96fd23.png) — official guide image; exact point release unspecified.
- [Apple Universal Clipboard transfer illustration](https://cdsassets.apple.com/live/7WUAS350/images/macos/ventura/macos-ventura-macbook-air-m2-ios-16-iphone-14-pro-universal-control-copy-paste.png) — macOS Ventura 13/iOS 16; legacy clipboard concept reference.
- [Apple Universal Control overview image](https://cdsassets.apple.com/live/7WUAS350/images/macos/ventura/macos-ventura-ios-16-macbook-pro-16in-ipad-pro-11-in-universal-control-hero.png) — macOS Ventura 13/iPadOS 16; legacy topology reference.
- [Apple Universal Control pointer push-through image](https://cdsassets.apple.com/live/7WUAS350/images/macos/ventura/macos-ventura-ios-16-macbook-pro-16in-ipad-pro-11-in-universal-control-mouse-push-through.jpg) — macOS Ventura 13/iPadOS 16; legacy pointer-boundary reference.
- [Apple Sidecar Move to iPad window menu](https://cdsassets.apple.com/live/7WUAS350/images/macos/sequoia/macos-sequoia-macbook-air-13in-full-screen-menu-move-to-ipad.png) — macOS Sequoia 15; legacy window-transfer UI reference.
- [Apple iPhone notification-on-Mac screenshot](https://cdsassets.apple.com/live/7WUAS350/images/macos/tahoe/macos-tahoe-26-iphone-mirroring-notifications-health-fitness.png) — macOS Tahoe 26 support image; link verified in article, binary retrieval cache-missed.
- [Apple iPhone Live Activity in menu-bar screenshot](https://cdsassets.apple.com/live/7WUAS350/images/macos/tahoe/macos-tahoe-26-iphone-%20mirroring-live-activity-from-iphone.png) — macOS Tahoe 26 support image; link verified in article, binary retrieval cache-missed.


## Benchmark and native capture protocol

Do not quote AirDrop speed from a review as a number. For a reproducible benchmark, fix both device models, OS builds, radio/network topology, distance, battery state, file count, aggregate bytes and payload types. Run repeated trials for local-range and internet-continuation cases; report median, p95, throughput, failures and retries. For Sidecar and Mirroring, capture window geometry, scale, input traces, frame pacing, reconnection and app layout at each supported orientation.

**Current execution:** 84 proposed fixtures; 0 reference captures, 0 target captures, 0 measured values and 0 accepted. The fixture set is a test contract, not evidence that behaviors were run on a Mac.

## Linux translation boundary

Reproduce user-visible concepts only where a local Linux mechanism supports them: activity continuation, transient clipboard transfer, encrypted peer transfer, cloud sync state, shared input, virtual display, remote device UI and media streaming. Use explicit opt-in, device trust, permission and revoke states. Do not claim wire compatibility with Apple's Continuity protocols or Apple Account services without a tested, documented implementation.

## Evidence and limitations

- Apple Support and Developer documentation are primary for published requirements and APIs, including [TN3210 for iPhone Mirroring](https://developer.apple.com/documentation/technotes/tn3210-optimizing-your-app-for-iphone-mirroring), [TN3212 for Sidecar touch](https://developer.apple.com/documentation/technotes/tn3212-adopting-gesture-recognizers-for-sidecar-touch-support), and [iOS 27 release notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes). Search-indexed pages are labeled `INDEXED` in the source directory where full text was not opened.
- Directly opened Apple Support articles also include [Universal Clipboard](https://support.apple.com/en-gb/102430), [Universal Control](https://support.apple.com/en-gb/102459), [Sidecar](https://support.apple.com/en-gb/102597), and [iPhone notifications and Live Activities on Mac](https://support.apple.com/en-gb/120684).
- Independent reviews are used only for qualitative release-era observations; they do not establish exact 27.2.1 geometry, protocol internals or reproducible benchmark values.
- The image registry distinguishes official marketing/support images from macOS 27 release-era editorial screenshots. None is calibrated to build `26B131`.
- Three new developer sources were added for TN3210, iOS 27 release notes and WWDC26 app adaptivity. Early iOS 27 resize regressions are retained as point-release QA history, not asserted as current 27.2.1 bugs.
- No native Mac, independent reviewer or connected D_AI mission runtime was available for this batch. All empirical acceptance remains `OPEN`.