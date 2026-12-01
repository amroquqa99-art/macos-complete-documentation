# G27 external evidence federation / توحيد مصادر الأطلس

Reference: 27.2.1 (26B131), 2026-11-09; verified 2026-12-01. Apple lists 27.3 beta 2 (26C5047e), Nov 16, separately. This is a research index, NOT full coverage or acceptance. Read the existing [experience plan](../G27_EXPERIENCE_PLAN.md).

## AI retrieval contract
Join the exact component ID in [component evidence routes](g27-component-evidence.json) to the specification, [source directory](g27-source-directory.json) and [visual links](g27-visual-links.json). Route = discovery lead, not proof. Open the precise source before asserting a feature; resolve versions, hardware, region, account and accessibility. DIRECT_IMAGE_INSPECTED means the image was opened/rendered and visually inspected; evidence_class distinguishes official marketing/support images from independent editorial/beta screenshots. GALLERY_LABEL_ONLY is only a selector, not a media file. The 156 legacy selectors now have route_verification=UNVERIFIED because the current parent archive index lists macOS 26 as newest and the macOS 27 route could not be verified. No captures are calibrated to 26B131. Do not infer motion, pixel dimensions, alpha or timing from compressed images. No third-party images or fonts redistributed. No digests invented. Record image provenance and license before retaining copies.

| Metric | Count |
|---|---:|
| source routes | 240 |
| direct_images | 27 |
| gallery_selectors | 156 |
| components | 390 |
| component_direct | 41 |
| component_gallery (unverified only) | 73 |
| component_missing | 270 |
| component_reference_only | 6 |
| verified_gallery_images | 0 |
| G27-18 reference image links | 4 |
| G27-22 reference image links | 16 |\n| G27-23 reference image links | 12 |\n| official direct image links (all rounds) | 6 |\n| G27-23 source routes | 30 |\n| G27-23 claims | 28 |\n| G27-23 relations | 35 |\n| G27-23 fixtures | 68 |
| G27-22 sources | 29 |
| G27-22 claims | 51 |
| G27-22 relations | 119 |
| G27-22 fixtures | 84 |
| global source records | 864 |
| global claims | 1316 |
| evidence relations | 1768 |

## Source directory
- [release](https://developer.apple.com/news/releases/) — official; DIRECT_TEXT. Stable and beta build separation; 27.2.1 26B131 Nov 9; 27.3 beta 2 Nov 16.
- [update](https://support.apple.com/en-us/127257) — official; DIRECT_TEXT. 27.2 personal context, Messages suggestions, Photos shared albums, SynthID, Podcasts Home, FaceTime interpreters.
- [guide](https://support.apple.com/en-gb/guide/mac-help/welcome/27) — official; INDEXED. 27 user workflows; inspect specific child pages.
- [whats-new](https://support.apple.com/en-gb/guide/mac-help/apd07d671600/27/mac) — official; INDEXED. Feature discovery.
- [release-notes](https://developer.apple.com/documentation/macos-release-notes/macos-27-release-notes?changes=latest_minor) — official; INDEXED. 27 SDK APIs and regressions; not universal runtime availability.
- [beta-notes](https://developer.apple.com/documentation/macos-release-notes/macos-27_3-release-notes) — official; INDEXED. 27.3 beta; excluded from stable baseline.
- [apple-product](https://www.apple.com/os/macos/) — official; INDEXED. Product illustrations and feature descriptions; marketing not measurement.
- [design-kit](https://developer.apple.com/design/resources/) — official; DIRECT_TEXT. 27 Figma and Sketch templates; actual kit not downloaded; license limits.
- [design-news](https://developer.apple.com/design/whats-new/) — official; INDEXED. Sep 17 updated components, colors and icons.
- [wwdc](https://developer.apple.com/videos/play/wwdc2026/102/?id=506) — official; INDEXED. Unified toolbar, show borders, layered icons; not final capture.
- [display-guide](https://support.apple.com/en-ie/guide/mac-help/mh40768/27/mac/27) — official; INDEXED_429. Display settings, capability gates; direct request rate-limited.
- [compat](https://support.apple.com/en-us/127255) — official; INDEXED. Apple silicon compatibility; model-specific features differ.
- [security](https://support.apple.com/en-by/149718) — official; INDEXED. 27.2.1 security fixes.
- [enterprise](https://support.apple.com/en-us/148830) — official; INDEXED. 27 managed-device variants.
- [gallery](https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/) — independent-gallery; UNVERIFIED_ROUTE. Target route not verified; current [parent index](https://512pixels.net/projects/aqua-screenshot-library/) lists macOS 26 Tahoe as newest; 156 selectors are not images.
- [gallery-compare](https://512pixels.net/projects/aqua-screenshot-library/compare/) — independent-gallery; DIRECT_TEXT. Historical visual comparison.
- [macstories](https://www.macstories.net/stories/macos-27-the-macstories-review/) — independent-review; DIRECT_TEXT. 15-page review TOC; selected pages 2, 10, 13 inspected.
- [macstories-design](https://www.macstories.net/stories/macos-27-the-macstories-review/2/) — independent-review; DIRECT_TEXT. Menu icon restraint, toolbar and transparency.
- [macstories-performance](https://www.macstories.net/stories/macos-27-the-macstories-review/10/) — independent-review; DIRECT_TEXT. Subjective everyday responsiveness observations, not benchmark.
- [macstories-other](https://www.macstories.net/stories/macos-27-the-macstories-review/13/) — independent-review; DIRECT_TEXT. Display restoration, 4K/120Hz example, background Dock indicator and pull-to-refresh.
- [sixcolors](https://sixcolors.com/post/2026/09/macos-27-golden-gate-review-bridging-the-tahoe-gap/) — independent-review; DIRECT_TEXT. 26/27 Finder, Photos, corners, traffic lights and sidebars comparison.
- [ars](https://arstechnica.com/gadgets/2026/09/macos-27-golden-gate-the-ars-technica-review/) — independent-review; DIRECT_TEXT. Matched M1 storage comparison, beta 7 not stable.
- [macrumors](https://www.macrumors.com/2026/09/17/new-features-changes-macos-27/) — independent-review; DIRECT_TEXT. 50 illustrated features; only inspected sections support claims.
- [osimulator](https://www.osimulator.com/os/macos/) — simulation; DIRECT_TEXT. Settings simulator; not native screenshots.
- [defaults](https://macos-defaults.com/) — independent-project; DIRECT_TEXT. Dock/Finder/mouse/trackpad/Mission Control preference demos; verify version.
- [defaults-repo](https://github.com/yannbertrand/macos-defaults) — independent-project; INDEXED. Differential settings research; no live write commands.
- [hammerspoon](https://www.hammerspoon.org/docs/) — independent-project; INDEXED. Window, input, screen, audio and event API discovery.
- [hs-window](https://www.hammerspoon.org/docs/hs.window.html) — independent-project; INDEXED. Coordinate and Space constraints; private APIs fragile.
- [hs-spaces](https://www.hammerspoon.org/docs/hs.spaces.html) — independent-project; INDEXED. Space/fullscreen constraints; verify stable build.
- [hs-eventtap](https://www.hammerspoon.org/docs/hs.eventtap.html) — independent-project; INDEXED. Secure Input constraints; no bypass.
- [yabai](https://github.com/asmvik/yabai) — independent-project; INDEXED. Window management and Spaces; version-gated; no security weakening.
- [spacekit](https://github.com/cehbz/spacekit/blob/main/macos-spaces-research.md) — independent-project; INDEXED. Older 26.5.1 observations; not 27.
- [betterdisplay](https://github.com/waydabber/betterdisplay) — independent-project; INDEXED. Display scaling, HDR, DDC, virtual displays; third-party app not stock OS.
- [asahi](https://asahilinux.org/docs/platform/introduction/) — independent-project; INDEXED. Apple silicon boot and hardware; not Intel laptop.
- [apple-oss](https://github.com/apple-oss-distributions) — official-source; INDEXED. Pin distribution tag and license; closed shell not included.
- [mscp](https://pages.nist.gov/macos_security/) — independent-project; INDEXED. 27 security compliance baseline; not visual benchmark.
- [sofa](https://sofa.macadmins.io/) — independent-project; INDEXED. Release metadata; cross-check against Apple.
- [eclectic-boot](https://eclecticlight.co/2026/09/29/create-an-external-boot-disk-in-golden-gate/) — independent-project; INDEXED. 27 external boot/APFS research.
- [eclectic-mints](https://eclecticlight.co/mints-a-multifunction-utility/) — independent-project; INDEXED. Diagnostic logs and subsystems.
- [nbc-air](https://www.notebookcheck.net/Insane-performance-and-efficiency-without-fans-Apple-MacBook-Air-13-M5-Entry-Review.1242707.0.html) — benchmark; DIRECT_TEXT. March 2026 hardware review predates 27; hardware metrics only.
- [nbc-pro](https://www.notebookcheck.net/Apple-MacBook-Pro-M5-2025-review-The-fastest-single-core-performance-in-the-world.1144391.0.html) — benchmark; INDEXED. 2025 hardware review, display PWM and response; predates 27.
- [computerbase](https://www.computerbase.de/artikel/prozessoren/apple-m6-m5-m4-m3-m2-m1-benchmarks.99501/) — benchmark; INDEXED. Mixed chips and 26/27; confounded.
- [beta-benchmark](https://preslav.me/2026/07/29/installing-macos-27-m1/) — individual-test; INDEXED. M1 Mini Sequoia versus beta; not stable.
- [wayland-color](https://wayland.freedesktop.org/docs/book/Color.html) — linux-upstream; INDEXED. Content image descriptions and output preferences; probe actual protocol.
- [wayland-arch](https://wayland.freedesktop.org/docs/book/Architecture.html) — linux-upstream; INDEXED. Compositor ownership and atomic KMS.
- [mutter-display](https://browse.dgit.debian.org/mutter.git/tree/data/dbus-interfaces/org.gnome.Mutter.DisplayConfig.xml) — linux-upstream-mirror; INDEXED. Interface mirror; pin installed version.
- [drm](https://docs.kernel.org/gpu/drm-kms.html) — linux-upstream; INDEXED. HDR properties, display pipeline; probe driver, no raw writes.
- [air-spec](https://support.apple.com/en-us/126320) — official; INDEXED. M5 Air physical display/battery; not all Macs.

## Direct images
- [menus](https://cdn.macstories.net/images/uploads/2026/09/12/download-1789223230153-5996c7aeb0.png) — shell.application-menus, visual.iconography, shell.menu-bar, app.preview. Tahoe vs 27 Preview File menu; compare separators, disabled items, glyph density and selection. Composite, scale unknown. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/2/))
- [glass](https://cdn.macstories.net/images/uploads/2026/09/12/liquid-glass-slider-comparison-1789219103054-3a50da3f6a.png) — visual.liquid-glass, visual.opacity, visual.transparency, visual.blur, window.toolbar, app.system-settings. Three transparency slider positions; rendered preview, not calibrated alpha. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/2/))
- [photos-toolbar](https://cdn.macstories.net/images/uploads/2026/09/12/photos-toolbar-tahoe-golden-gate-1789224483885-d740064450.png) — app.photos, window.toolbar, visual.visual-hierarchy, window.traffic-lights. Stacked Photos comparison; different content, structural only. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/2/))
- [finder-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/two-windows-gg-tahoe-6c.jpg?quality=90&ssl=1&w=1380) — app.finder, window.toolbar, window.title-bar, visual.corner-radii, visual.iconography. Finder window comparison; compressed crop. ([parent](https://sixcolors.com/post/2026/09/macos-27-golden-gate-review-bridging-the-tahoe-gap/))
- [photos-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/photos-compare-tahoe-gg-6c.jpg?quality=90&ssl=1&w=1380) — app.photos, window.toolbar, visual.depth. Photos 26/27 toolbar and sidebar comparison; compressed crop. ([parent](https://sixcolors.com/post/2026/09/macos-27-golden-gate-review-bridging-the-tahoe-gap/))
- [ask-siri](https://images.macrumors.com/t/P_erTa0tR8ku-_oeZMFBlSdH8E0%3D/400x0/article-new/2026/09/ask-siri-or-search.jpg?lossy=) — shell.spotlight, app.siri, ecosystem.siri. Search or Ask; 400px derivative; eligibility separate. ([parent](https://www.macrumors.com/2026/09/17/new-features-changes-macos-27/))
- [appearance](https://images.macrumors.com/t/pAlhrUChLSidaD15haI6QV_YAAc%3D/400x0/article-new/2026/09/liquid-glass-slider.jpg?lossy=) — app.system-settings, visual.dark-appearance, visual.liquid-glass. Dark Appearance; annotated derivative. ([parent](https://www.macrumors.com/2026/09/17/new-features-changes-macos-27/))
- [visual-intelligence](https://images.macrumors.com/t/550VYcnNAEUviazU2rP_qljTs9k%3D/400x0/article-new/2026/09/visual-intelligence-macos.jpg?lossy=) — ecosystem.visual-intelligence, shell.system-overlays. Screen selection and contextual actions; derivative. ([parent](https://www.macrumors.com/2026/09/17/new-features-changes-macos-27/))
- [displays](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-72307-pm2x-1789255418656-aba6d25239.png) — hw.external-displays, hw.display-scaling, hw.adaptive-refresh-rate, window.multiple-displays, app.system-settings. Two displays, scale previews, color profile, 120 Hz, rotation, TV, Night Shift. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/13/))
- [dock-background](https://cdn.macstories.net/images/uploads/2026/09/12/untitled-18-1789255842646-e6a6d1131b.png) — shell.dock, shell.dock-tiles, service.background-tasks, edge.close-vs-quit. Dark vs light-gray Dock indicators; exact colors unknown. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/13/))
- [intel-warning](https://cdn.macstories.net/images/uploads/2026/09/12/codex-image-sep-12-2026-07-40-00-pm-1789256432313-012650677e.png) — app.system-settings, arch.dyld, window.modal-windows. Warning listing Intel apps; precise build unknown. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/13/))
- [network-finder](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-43645-pm2x-1789245518143-c153b2b818.png) — app.finder, hw.wi-fi, fs.hierarchy. Network Finder listing; cannot quantify speed. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/10/))
- [spotlight-results](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-42054-pm2x-1789244723349-ec2e3419c2.png) — shell.spotlight, fs.spotlight-indexing, visual.selection-styles. Dark results, filter chips and multiple apps; redact personal content in derivatives. ([parent](https://www.macstories.net/stories/macos-27-the-macstories-review/10/))

## Gallery lookup
[Golden Gate screenshot library](https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/) — search by exact selector from the visual index. Includes appearance modes, accent-color variants, Settings and native applications. Captures reported on Indigo MacBook Neo for theme variants; exact build unknown. Individual binary URLs have not been resolved. Stickies is an unmapped discovery lead, not a fabricated component.

## Remaining gaps
Every row remains OPEN for measured acceptance. For each component, record state, layout, geometry, type, material, input, motion, persistence, service/security boundary, accessibility, RTL, display scale and error paths. Nonvisual internals need trace/API evidence, not screenshots. Capture 26B131 native frames with hardware, color space, scale, timing, uncertainty, hash and license. Use explicit nulls for unknowns. Investigate all app manuals, remaining review chapters, individual screenshots, and compare the stable release with Fedora using matched scenarios; do not replace reference data with simulation. No independent reviewer or host measurement here.

## G27-18 source and asset additions

- [Apple macOS 27 UI Kit announcement](https://developer.apple.com/news/?id=e2lxw9l1) — official; expanded component/state coverage, code-aligned naming, resizing and macOS Dark Mode. [Figma](https://www.figma.com/community/file/1651309434229735362/macos-27) · [Sketch](https://www.sketch.com/s/57153a31-3379-4737-8ac6-dbfd6525f052) · [official thumbnail PNG](https://developer.apple.com/design/resources/images/thumbnails/Thumbnail-UIKit-macOS27_2x.png).
- [Apple Materials HIG](https://developer.apple.com/design/human-interface-guidelines/materials) · [Color](https://developer.apple.com/design/human-interface-guidelines/color) · [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) · [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) · [Motion](https://developer.apple.com/design/human-interface-guidelines/motion).
- [AppKit NSVisualEffectView](https://developer.apple.com/documentation/appkit/nsvisualeffectview) · [NSWindow](https://developer.apple.com/documentation/appkit/nswindow) · [backingScaleFactor](https://developer.apple.com/documentation/appkit/nswindow/backingscalefactor).
- [Third-party Apple Design System catalog](https://github.com/mjmirza/apple-design-system) — discovery only; conflicting README badge, LICENSE and NOTICE terms; do not run its scripts or ingest as licensed data until resolved.
- [Extracted macOS 27 icons](https://github.com/ljmng7/macOS27-system-icons/tree/main/Application%20Icons) — 49 reconstructed packages; three linked previews; no exact build or redistribution rights.
- [pyguitest](https://github.com/ctrondlp/pyguitest) — beta cross-platform test-harness candidate; its documented Mac validation is one Mac 26 machine. [Naturo](https://github.com/AcePeak/naturo) is Windows-first; [Visual Regression Scanner](https://github.com/michaelblaess/visual-regression-scanner) is web/Playwright-only.
- [Full G27-18 audit, all 19 image links and measurement contract](../G27_18_VISUAL_MEASUREMENT.md).

## G27-19 official window chrome sources

- [WWDC26 Platforms State of the Union, session 102](https://developer.apple.com/videos/play/wwdc2026/102/) — 22:43–24:18: macOS 27 Liquid Glass diffusion/highlights, user slider, Show Borders, edge-to-edge sidebars, accent tint, tighter window radius and automatic toolbar scroll-edge effect.
- [Toolbars HIG](https://developer.apple.com/design/human-interface-guidelines/toolbars) · [Sidebars HIG](https://developer.apple.com/design/human-interface-guidelines/sidebars) · [Scroll Views HIG](https://developer.apple.com/design/human-interface-guidelines/scroll-views).
- [NSWindow](https://developer.apple.com/documentation/appkit/nswindow) · [ToolbarStyle](https://developer.apple.com/documentation/appkit/nswindow/toolbarstyle-swift.enum/unified) · [NSToolbar](https://developer.apple.com/documentation/appkit/nstoolbar/) · [NSToolbarItemGroup](https://developer.apple.com/documentation/appkit/nstoolbaritemgroup).
- [NSSplitViewItem full-height layout](https://developer.apple.com/documentation/appkit/nssplitviewitem/allowsfullheightlayout) · [NSBackgroundExtensionView](https://developer.apple.com/documentation/appkit/nsbackgroundextensionview) · [NSScrollEdgeEffectStyle](https://developer.apple.com/documentation/appkit/nsscrolledgeeffectstyle) · [Titlebar accessory](https://developer.apple.com/documentation/appkit/nstitlebaraccessoryviewcontroller).
- [G27-19 detailed contract and visual references](../G27_19_WINDOW_GLASS_CHROME.md) · [44 state fixtures](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json).

## G27-20 menu bar and menu sources

- [The Menu Bar HIG](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) — exact menu order, app menu, File/Edit/Format/View/Window/Help responsibilities, menu extras, space pressure and full-screen behavior.
- [Menus HIG](https://developer.apple.com/design/human-interface-guidelines/menus) — icon consistency and dynamic modifier-key alternates.
- [NSMenuItem](https://developer.apple.com/documentation/appkit/nsmenuitem) · [ImageVisibility](https://developer.apple.com/documentation/appkit/nsmenuitem/imagevisibility) · [NSMenuDelegate](https://developer.apple.com/documentation/appkit/nsmenudelegate).
- [NSStatusItem](https://developer.apple.com/documentation/appkit/nsstatusitem) · [NSStatusBar.statusItem(withLength:)](https://developer.apple.com/documentation/appkit/nsstatusbar/statusitem%28withlength%3A%29) · [SwiftUI MenuBarExtra](https://developer.apple.com/documentation/swiftui/menubarextra) · [MenuBarExtraStyle](https://developer.apple.com/documentation/swiftui/menubarextrastyle).
- [NSApplication.PresentationOptions](https://developer.apple.com/documentation/appkit/nsapplication/presentationoptions-swift.struct) — app-level full-screen/kiosk presentation constraints, not global Dock settings.
- [G27-20 full specification and 44 fixtures](../G27_20_MENU_BAR_MENUS.md).

## G27-21 Dock, notifications, Control Center and Spotlight sources

- [Desktop & Dock settings](https://support.apple.com/en-mt/guide/mac-help/mchlp1119/27/mac/27) · [Control Center](https://support.apple.com/en-mide/guide/mac-help/mchlc9d0e1f2/27/mac/27) · [Notification Center](https://support.apple.com/en-lamr/guide/mac-help/mchle7f8a9b0/27/mac/27).
- [Notification settings](https://support.apple.com/en-sg/guide/mac-help/mh40583/27/mac/27) · [Apple Intelligence notification summaries](https://support.apple.com/en-gb/guide/mac-help/mchldf5e4cb6/27/mac/27).
- [Spotlight keyboard shortcuts](https://support.apple.com/en-euro/guide/mac-help/mh26783/mac) · [Spotlight browse modes](https://support.apple.com/en-euro/guide/mac-help/mchl4d69efd3/mac).
- [Siri AI beta requirements and supported languages](https://support.apple.com/en-us/127893) · [Siri settings and Apple Intelligence language list](https://support.apple.com/guide/mac-help/siri-settings-on-mac-mchl3fd7fc15/27/mac/27).
- [NSDockTile](https://developer.apple.com/documentation/appkit/nsdocktile) · [Dock menus HIG](https://developer.apple.com/design/human-interface-guidelines/dock-menus) · [WidgetKit Controls](https://developer.apple.com/documentation/widgetkit/controls-collection).
- [UNUserNotificationCenter](https://developer.apple.com/documentation/usernotifications/unusernotificationcenter) · [Presentation options](https://developer.apple.com/documentation/usernotifications/unnotificationpresentationoptions) · [Interruption levels](https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel).
- [Core Spotlight indexing](https://developer.apple.com/documentation/corespotlight/adding-your-app-s-content-to-spotlight-indexes) · [CSSearchQuery](https://developer.apple.com/documentation/corespotlight/cssearchquery) · [NSUserActivity](https://developer.apple.com/documentation/foundation/nsuseractivity).
- [WidgetKit strategy](https://developer.apple.com/documentation/widgetkit/developing-a-widgetkit-strategy) — Mac Live Activities require 27.3+, not the 27.2.1 baseline.
- [G27-21 complete specification and 67 fixtures](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md).

## G27-22 Continuity and iCloud source routes

- [Apple Continuity feature requirements matrix](https://support.apple.com/en-gb/108046) · [macOS 27 Continuity guide](https://support.apple.com/en-gb/guide/mac-help/mchl1d734309/27/mac/27).
- [AirDrop: encrypted transfer, receiver consent, AirDrop codes and 30-day trust](https://support.apple.com/guide/mac-help/use-airdrop-to-send-items-to-nearby-devices-mh35868/mac).
- [Handoff](https://support.apple.com/en-mt/guide/mac-help/mchl732d3c0a/27/mac/27) · [Universal Clipboard](https://support.apple.com/en-ie/guide/mac-help/mchl70368996/27/mac/27) · [Universal Control](https://support.apple.com/en-euro/guide/mac-help/mchl412faecf/27/mac/27).
- [Universal Clipboard direct support](https://support.apple.com/en-gb/102430) · [Universal Control direct support](https://support.apple.com/en-gb/102459) · [Sidecar direct support](https://support.apple.com/en-gb/102597) · [iPhone notifications and Live Activities](https://support.apple.com/en-gb/120684).
- [Sidecar macOS 27 / iPadOS 27](https://support.apple.com/guide/ipad/use-your-ipad-as-a-second-display-ipad2b1aa3be/27/ipados/27) · [Apple TN3212 gesture recognizers for Sidecar touch](https://developer.apple.com/documentation/technotes/tn3212-adopting-gesture-recognizers-for-sidecar-touch-support).
- [iPhone Mirroring for iPhone](https://support.apple.com/guide/iphone/control-your-iphone-from-your-mac-iph505911a40/27/ios/27) · [macOS 27 guide](https://support.apple.com/en-gb/guide/mac-help/mchl444d53a6/27/mac/27).
- [Continuity Camera](https://support.apple.com/en-euro/guide/mac-help/mchl77879b8a/27/mac/27) · [AirPlay Receiver](https://support.apple.com/en-ie/guide/mac-help/mchld7e543a0/27/mac/27).
- [iCloud Drive](https://support.apple.com/en-gb/guide/mac-help/mchle5a61431/mac) · [Desktop and Documents](https://support.apple.com/en-us/109344) · [iCloud collaboration](https://support.apple.com/en-ie/guide/mac-help/mchl91854a7a/27/mac/27).
- [Auto Unlock with Apple Watch](https://support.apple.com/en-gb/guide/watch/apd4200675b8/27/watchos/27) · [NSUserActivity Handoff API](https://developer.apple.com/documentation/foundation/nsuseractivity).
- [TN3210: iPhone Mirroring app compatibility](https://developer.apple.com/documentation/technotes/tn3210-optimizing-your-app-for-iphone-mirroring) · [iOS 27 release notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes) · [WWDC26 UIKit adaptivity](https://developer.apple.com/videos/play/wwdc2026/278/).
- [MacStories macOS 27 review](https://www.macstories.net/stories/macos-27-the-macstories-review/10/) · [Ars Technica macOS 27 review](https://arstechnica.com/gadgets/2026/09/macos-27-golden-gate-the-ars-technica-review/) · [MacRumors Sidecar touch report](https://www.macrumors.com/2026/06/09/macos-27-brings-direct-touch-control-to-sidecar/).
- [G27-22 specification, exact image URLs and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md).

## G27-23 native app evidence federation

[Full app workflow and exact image list](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contract](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).

Official sources: [Safari Tabs](https://support.apple.com/en-euro/guide/safari/ibrw1045/27.0/mac/27), [Safari Notify Me](https://support.apple.com/en-ie/guide/safari/ak35p2kk9h5r/27.0/mac/27), [Apple Intelligence workflows](https://support.apple.com/en-ie/guide/mac-help/dom122pp864g/27/mac/27), [macOS 27 What's New](https://support.apple.com/en-lb/127257), [Mail Priority](https://support.apple.com/en-ie/guide/mail/mlhlp1003/16.0/mac/27), [Notes audio](https://support.apple.com/en-gb/guide/notes/apdb5106e334/4.13/mac/27), [Photos editing](https://support.apple.com/en-euro/guide/photos/pht304c2ace6/12.0/mac/27), [Photos Extend/Reframe and SynthID](https://support.apple.com/guide/photos/crop-extend-reframe-straighten-photos-videos-pht13f0918f0/mac), [Shared Albums](https://support.apple.com/en-ie/108916), [Preview USD formats](https://support.apple.com/en-euro/guide/preview/prvwenxw4tm2/11.0/mac/27), [Activity Monitor](https://support.apple.com/guide/activity-monitor/welcome/10.14/mac/27).

Independent review and image routes: [Six Colors public-beta review](https://sixcolors.com/post/2026/07/first-look-macos-golden-gate-public-beta/), [MacTechNews Finder screenshot](https://data.mactechnews.de/594650.png), [MacStories Finder screenshot](https://cdn.macstories.net/images/uploads/2026/07/12/screenshot-2026-07-12-at-34436-pm-1783885502672-aa4ee3eb48.png), [Digital Trends Safari composite](https://www.digitaltrends.com/tachyon/2026/05/Safari-on-all-Apple-Devices.jpg?resize=1800%2C1080), [Notebookcheck Preview screenshot](https://www.notebookcheck.org/fileadmin/Notebooks/News/_nc5/macOS27.jpg), [Tinhte Reframe beta screenshot](https://photo2.tinhte.vn/data/attachment-files/2026/06/9038907_Screenshot_2026-06-11_at_16.39.10.jpg). Official marketing and legacy support image links are itemized in G27-23. All images are link-only; no redistribution or calibration is claimed.

Important evidence limits: Calendar screenshots are Tahoe 26-era; the Notes screenshot is a 2024-era support asset; WWDC/product images are marketing; Safari topic-group threshold conflicts between Apple's guide and one review. None is a calibrated 26B131 capture.
