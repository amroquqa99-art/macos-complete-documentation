# G27-21 — Dock, Control Center, Notification Center, Spotlight and Siri AI

**Reference baseline:** macOS 27.2.1 / build 26B131, inherited from the atlas. No native Mac capture was available. This round distinguishes user-configurable settings, app integration APIs, system-owned UI and future version-gated features.

## 1. Dock — user settings and app integration are separate layers

Apple's Desktop & Dock settings expose independent controls for Dock size, magnification, position (left/bottom/right), minimize effect, titlebar double-click action (Fill/Zoom/Minimize/No Action), minimize into application icon, auto-hide, opening bounce, running-app indicators and suggested/recent apps.

| Surface | Grounded behavior | What must be captured |
|---|---|---|
| Position | Left, bottom or right edge | Dock orientation, desktop work area, safe insets |
| Magnification | Pointer proximity changes icon scale | Full magnification curve and neighbor displacement |
| Minimize | Genie/Scale effects are selectable | Trajectory, duration, frame pacing |
| Running indicator | Separate small indicator below app icon | Shape, active/inactive contrast |
| Recent items | Suggested/recent apps form a separate group | Group boundary and item persistence |
| Double-click titlebar | Fill, Zoom, Minimize or No Action | Actual frame result, not assumed macOS maximize behavior |

### NSDockTile

- Application tile defaults to `applicationIconImage`.
- App tile can display a short custom string badge, but not a smaller app-icon badge.
- Window tile defaults to a miniature of the window contents with a badge derived from the app Dock icon.
- A custom content view draws the entire tile. It suppresses the normal app badge; the label is overlaid.
- Cocoa does not automatically redraw custom tile content. Call `display()` after updates.
- Dock menu contents vary depending on whether the app is open. Custom actions should also exist in the app or menu bar.

Sources: [Desktop & Dock settings](https://support.apple.com/guide/mac-help/mchlp1119/27/mac/27) · [NSDockTile](https://developer.apple.com/documentation/appkit/nsdocktile) · [NSApplication.dockTile](https://developer.apple.com/documentation/appkit/nsapplication/docktile) · [Dock menus HIG](https://developer.apple.com/design/human-interface-guidelines/dock-menus) · [applicationDockMenu](https://developer.apple.com/documentation/appkit/nsapplicationdelegate/applicationdockmenu%28_%3A%29)

## 2. Control Center — user-configurable modules and privacy indicators

Users can add, remove, reorder and resize supported controls; pin controls to the menu bar; and drag menu-bar items off with Command-drag. Modules include AirDrop, Wi-Fi, Focus, Sound, Now Playing, Battery, Accessibility and Fast User Switching.

Privacy indicators are not ordinary decorative status icons:

| Indicator | Meaning |
|---|---|
| Orange dot | Microphone in use |
| Green dot | Camera in use |
| Purple dot | System audio recording |
| Arrow | Location in use |

Only one privacy dot is shown at a time. The Control Center panel can identify which app is using the microphone, camera, location or system audio. Preserve this priority and attribution model; do not show four simultaneous dots merely because four capabilities are active.

Third-party Mac apps can provide WidgetKit controls that users place in Control Center or as menu-bar items. This is an integration API, not permission to redraw the complete Control Center.

Sources: [Use Control Center](https://support.apple.com/en-mide/guide/mac-help/mchlc9d0e1f2/27/mac/27) · [WidgetKit Controls](https://developer.apple.com/documentation/widgetkit/controls-collection)

## 3. Notification Center and notification delivery

### Notification Center interaction

Open by clicking date/time or swiping left with two fingers from the right edge of the trackpad. Close by clicking the desktop/date or swiping right. Notifications are grouped into app stacks; expand/collapse, inline actions and clearing are distinct operations. Widgets live below the notifications and have their own resize/remove behavior.

### User settings

| Setting | Values |
|---|---|
| Show previews | Always / When Unlocked / Never |
| Notification placement | Desktop / Notification Center / Lock Screen |
| Alert style | Temporary / Persistent |
| Display sleep | Allow / Pause |
| Locked screen | Allow / Pause |
| Mirroring or sharing | Allow / Pause |
| Time-sensitive alerts | User-controlled |
| Critical alerts | Requires app entitlement and user permission |

### UserNotifications API contract

- Request authorization in context, before scheduling. The first request prompts; subsequent requests do not. Users can change permission later.
- Assign `UNUserNotificationCenterDelegate` before app launch finishes. It handles foreground presentation and selected actions.
- Foreground options are `banner`, `list`, `badge`, and `sound`. The old `alert` option is deprecated; use `banner` and `list`.
- Interruption levels: passive, active (default), timeSensitive and critical. TimeSensitive can pass Focus/summary controls if the user allows it. Critical bypasses mute/Do Not Disturb and requires an approved entitlement.
- `threadIdentifier` groups related notifications; `categoryIdentifier` selects action categories; `relevanceScore` influences the featured summary; `summaryArgument` supplies context.

### Apple Intelligence summaries

macOS 27 can summarize long or stacked notifications and offer Reduce Interruptions Focus. This is a capability-gated state: summaries may be unavailable because of language, region, hardware, settings or usage limits. Never render a working summary control when the feature is unavailable.

Sources: [Get notifications](https://support.apple.com/en-lamr/guide/mac-help/mchle7f8a9b0/27/mac/27) · [Notifications settings](https://support.apple.com/en-sg/guide/mac-help/mh40583/27/mac/27) · [Summarize notifications](https://support.apple.com/en-gb/guide/mac-help/mchldf5e4cb6/27/mac/27) · [UNUserNotificationCenter](https://developer.apple.com/documentation/usernotifications/unusernotificationcenter) · [Presentation options](https://developer.apple.com/documentation/usernotifications/unnotificationpresentationoptions) · [Interruption levels](https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel)

## 4. Spotlight — browse modes, keyboard contract and local indexing

Spotlight supports four browse modes:

| Mode | Shortcut |
|---|---|
| Applications | Command-1 |
| Files | Command-2 |
| Actions | Command-3 |
| Clipboard | Command-4 |

Other shortcuts: Command-Space opens; Space opens Quick Look; Command reveals the result path; Return opens; Option-Command-Space opens Finder search; Tab searches within an app; slash filters results.

Core Spotlight is a private on-device index for app content. Use named indexes; create a protected index for sensitive content; remove index entries when the source data is deleted. `NSUserActivity.isEligibleForSearch` defaults false; set it only for relevant user-initiated activity. `CSSearchQuery` searches the app's indexed content. These APIs feed the system UI; they do not let an app skin or replace the Spotlight panel.

Sources: [Spotlight keyboard shortcuts](https://support.apple.com/en-euro/guide/mac-help/mh26783/mac) · [Browse modes](https://support.apple.com/en-euro/guide/mac-help/mchl4d69efd3/mac) · [Core Spotlight indexing](https://developer.apple.com/documentation/corespotlight/adding-your-app-s-content-to-spotlight-indexes) · [CSSearchQuery](https://developer.apple.com/documentation/corespotlight/cssearchquery) · [NSUserActivity](https://developer.apple.com/documentation/foundation/nsuseractivity)

## 5. Siri AI and language/region capability gates

The published Apple Intelligence language list contains 16 languages; Siri AI beta starts with six: English, French, Japanese, Korean, Portuguese and Spanish. Arabic is absent from both published lists. Siri AI also requires a supported Apple Silicon Mac (M1 or later, or MacBook Neo A18 Pro), matching device and Siri language, and an eligible Apple Account region. The feature is beta and usage limits may apply.

Siri AI capabilities include personal-context understanding, onscreen awareness and app actions. This is separate from Arabic localization: an Arabic UI can exist while Siri AI remains unavailable. The implementation must show an accurate unavailable state rather than fabricating Arabic AI behavior.

- [How to get Siri AI](https://support.apple.com/en-us/127893)
- [Siri settings on Mac](https://support.apple.com/guide/mac-help/siri-settings-on-mac-mchl3fd7fc15/27/mac/27)
- [Apple Intelligence language and device availability](https://support.apple.com/en-us/121115)

### Version gate: Live Activities

Apple's WidgetKit strategy states that Macs can mirror Live Activities from a nearby iPhone, while creating Live Activities for Mac apps requires **macOS 27.3 or later**. The atlas's inherited 27.2.1 / 26B131 baseline must not include native Mac-created Live Activities as a shipping feature. Record it as a future-version gate.

[WidgetKit strategy](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy)

## 6. Exact visual references

- [dock-background](https://cdn.macstories.net/images/uploads/2026/09/12/untitled-18-1789255842646-e6a6d1131b.png) — `shell.dock, shell.dock-tiles, service.background-tasks, edge.close-vs-quit`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [spotlight-results](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-42054-pm2x-1789244723349-ec2e3419c2.png) — `shell.spotlight, fs.spotlight-indexing, visual.selection-styles`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.
- [ask-siri](https://images.macrumors.com/t/P_erTa0tR8ku-_oeZMFBlSdH8E0%3D/400x0/article-new/2026/09/ask-siri-or-search.jpg?lossy=) — `shell.spotlight, app.siri, ecosystem.siri`; 27 release-era; exact point build unknown; some comparisons include 26; uncalibrated.

For Control Center and Notification Center, the official Apple Support pages above contain embedded screenshots and diagrams. Their standalone media URLs were not independently resolved in this round; the pages are the verified visual entry points. Do not relabel page-embedded images as separately retrieved binaries.

## 7. System UI boundary

Public APIs cover app integration, not the complete system-owned interface:

- Dock: app tile, badge and app-specific Dock menu.
- Control Center: WidgetKit controls.
- Notification Center: notification payload, actions, grouping and foreground presentation.
- Spotlight: private on-device indexing and app search queries.
- Siri AI: system capability and app-action integration.

The Linux implementation must reproduce the shell surfaces from measured reference captures, not mistake an app integration API for the Dock, Control Center or Spotlight implementation.

## 8. Acceptance and capture plan

The [machine-readable contract](23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) defines 67 fixtures across Dock, Control Center, Notification Center, Spotlight, Siri AI and version-gated Live Activities. All captures, geometry, interaction traces and measurements remain null/OPEN. No Dock size, magnification curve, notification banner duration, Spotlight panel dimensions, blur or transition timing is guessed.

## Evidence status

- 26 source records, 23 claims and 27 component cross-references.
- 67 fixtures proposed; zero reference or target captures.
- Arabic is explicitly marked unsupported for the published Apple Intelligence/Siri AI language lists.
- macOS 27.3+ Live Activities are not part of the 27.2.1 baseline.
- No native Mac, host changes, independent reviewer or D_AI runtime. D_AI core/research instructions were read; native mission/evidence tools are not connected.
