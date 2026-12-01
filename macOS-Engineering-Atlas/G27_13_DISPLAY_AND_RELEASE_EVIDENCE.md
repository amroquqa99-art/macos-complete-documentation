# G27-13 — Displays, release changes and benchmark evidence

Reference stable 27.2.1 / 26B131. This is a source-scoped engineering handoff, not measured parity. The [source directory](21_EVIDENCE_LIBRARY/g27-source-directory.json) gives provenance and access status; the [visual index](21_EVIDENCE_LIBRARY/g27-visual-links.json) links individual images and named gallery selectors.

## 1. Stable release change ledger
Official [Apple point updates](https://support.apple.com/en-us/127257), lines 36–96 inspected 2026-12-01. 27.2.1 is a corrective/security update; it is not a separate new feature list. The following is a selected gap-oriented extraction, not the complete Apple guide. All entries require reference tests.

| Release | Component | Observable change / engineering acceptance candidate |
|---|---|---|
| 27.0 | shell.spotlight, app.siri | Search and assistant share an entry point when enabled; test ordinary search without assistant eligibility. |
| 27.0 | app.siri | Conversation history and cross-device continuation where available; test account and rollout gating. |
| 27.0 | ecosystem.visual-intelligence | Shift-Command-Space selects screen content; inspect selection, cancellation, permission and eligible action dispatch. |
| 27.0 | app.photos | Spatial reframing, extension and improved object removal; track entitlement and original/edited state. |
| 27.0 | app.safari | Topic grouping, page-change monitoring and described extensions; separate background work, opt-in, permissions and offline states. |
| 27.0 | app.shortcuts | Natural-language workflow authoring; require explicit confirmation for effects and safe action registry. |
| 27.0 | visual.liquid-glass, window.toolbar | Transparency slider and consistent toolbar structure; test default and endpoints with busy backdrops. |
| 27.0 | app.system-settings | Child safety controls including browsing approval, time allowances and schedules; enforce on authoritative backend, not cosmetic switches. |
| 27.0 | fs.spotlight-indexing, ecosystem.airdrop, app.finder | Advertised search/network transfer and enumeration responsiveness improvements; test paired latency, throughput and reliability. |
| 27.2 | app.siri | Prior-conversation context and wider personal-data sources; test opt-in, missing data, exclusions and privacy. |
| 27.2 | shell.spotlight | Unified excluded-apps policy across Siri, Search and suggestions; stale provider results must not leak. |
| 27.2 | app.mail | Writing assistance from compose formatting controls; conditional feature. |
| 27.2 | ecosystem.siri | Added language eligibility; do not infer Arabic support or universal regional rollout. |
| 27.2 | app.messages | Contextual suggestions can lead to Calendar or Reminders actions; no automatic mutations from preview. |
| 27.2 | app.photos | Shared-album caption/comment editing, duplicate prevention and expiration reminders; test consent and server-dependent states. |
| 27.2 | app.photos, app.image-playground | SynthID support for identifying generated/modified images; distinguish detection from certainty. |
| 27.2 | app.podcasts | Home separates newly available episodes from partially played ones; preserve playback position. |
| 27.2 | app.facetime | Third-party interpreting/captioning participation; permission and availability are explicit. |
| 27.2.1 | security.system-updates | Maintenance/security fixes; use official security bulletin and build identity. |
| 27.3 beta | — | Separate future/beta track; no promotion to stable until official release verification. |

## 2. Editorial microdetail evidence

From [MacStories design](https://www.macstories.net/stories/macos-27-the-macstories-review/2/), [Six Colors](https://sixcolors.com/post/2026/09/macos-27-golden-gate-review-bridging-the-tahoe-gap/) and [MacStories other changes](https://www.macstories.net/stories/macos-27-the-macstories-review/13/). These are release-era observations, not exact 26B131 measurements. Consult direct visual IDs in the image index.

| Feature | Reference observation | Implementation/verification |
|---|---|---|
| File menu | Fewer decorative glyphs, retained meaningful icons, distinct disabled and selected items (menus) | Compare identical command list, pointer/keyboard selection and submenu behavior. |
| Transparency | Appearance preview and varying toolbar opacity (glass, appearance) | Implement semantic material preference; sample each slider position on same backdrop, preserve legibility and accessibility. |
| Finder/Photos | Edge-attached sidebars, revised toolbar treatment, refined rounded corners (finder-windows, photos-toolbar, photos-windows) | Distinguish actual surface shapes from theme-dependent controls; measure app-specific tokens. |
| Window focus | More visible active/inactive distinction reported; verify independently | Test active, inactive, key, main, modal and overlay states separately; no global shadow assumption. |
| Dock state | Gray dot for still-running background application versus dark dot for open app (dock-background) | Separate window state, app lifecycle and actual background process ownership; stop action must use authorized service. Do not equate Linux processes one-to-one with Apple bundles. |
| Refresh gesture | Reviewer reports downward trackpad refresh in Safari, Mail, News and Calendar | Distinguish overscroll from refresh; one action per gesture; cancel on reversal or unsupported context. |
| Open/Save dialogs | Reviewer reports Recents shortcut and resize for standalone windows | Verify shortcut conflict and sheet-vs-window cases before adopting. |
| Wired network | Reviewer reports Ethernet-specific menu-bar status icon | Select actual active link, handle mixed networks, no false connectivity. |
| Display setup | 120 Hz example, scale presets and per-display configuration (displays) | Hardware-dependent; never offer mode solely because screenshot shows it. |

## 3. Display and hardware engineering contract
Apple [Displays settings, 27](https://support.apple.com/en-ie/guide/mac-help/mh40768/27/mac/27): indexed text, direct HTTP 429. [Adaptive Sync](https://support.apple.com/en-tj/guide/mac-help/mchld453162e/27/mac/27), [reference workflow](https://support.apple.com/en-euro/guide/mac-help/mhlp275mr4b19/mac), [AppKit backing conversion](https://developer.apple.com/documentation/appkit/nswindow/backingscalefactor?changes=_1): indexed documentation, not runtime. [MacStories display page](https://www.macstories.net/stories/macos-27-the-macstories-review/13/) directly inspected. It reports improved reconnection/placement and one 4K/120 Hz monitor; that is not a guarantee for all devices.

| Domain | macOS behavior/evidence | Independent Fedora candidate and failure semantics |
|---|---|---|
| Resolution/Retina | Separate logical layout, backing conversion and physical pixels; display pane has scale previews in review image | Store logical rect, buffer transform, output mode and scale separately. Recalculate on output transition; toolkit adapter rounds consistently, not double scale. |
| Arrangement | Display roles and mirroring are configuration-dependent; reviewer reports restored windows/Spaces | Compositor is sole authority; stage candidate config, apply against current generation, read back, revert on timeout or hotplug. Never invent monitor identity from connector alone. |
| Refresh | Fixed or adaptive on supported display | Enumerate actual driver/output modes; unsupported refresh disabled; distinguish fixed presentation periods from variable intervals. |
| HDR | Display guide lists conditional HDR controls; capture depends on hardware and virtual-display settings | Require end-to-end compositor, driver, monitor and content format support. SDR fallback with accessible contrast; no global fake gamma. |
| True Tone | Guide associates ambient-light adaptation with supported displays | Ambient sensor and calibration are independent capabilities; unavailable is unsupported, not a simulated equivalent. |
| Night Shift | Separate color-temperature scheduling/control from appearance | Existing authorized color service; account for clock, timezone, schedule, external color-managed work and disabled mode; do not apply temperature twice. |
| Profile/rotation | Review screenshot shows per-output color profile and rotation controls | ICC metadata + compositor transform; preserve pointer mapping, input coordinates and text clarity. |
| Notch/physical cutout | Hardware-specific safe region; no measured shape here | Logical per-output exclusion area, not universally drawn notch; preserve panel and fullscreen usable geometry. |
| Attach/detach | Display placement restoration reported in editorial testing | Snapshot display generation and window IDs, reconcile absent outputs to accessible workarea; only restore matching windows, no cross-session restoration. |
| GPU/energy | High resolution/refresh and HDR influence composition budget; actual cost unknown | Evaluate iGPU/dGPU residency, copy cost, VRAM, missed intervals and power; avoid per-frame polling and fallback to static materials before dropping input responsiveness. |

Linux sources: [Wayland color management](https://wayland.freedesktop.org/docs/book/Color.html), [Wayland architecture](https://wayland.freedesktop.org/docs/book/Architecture.html), [Mutter DisplayConfig mirror](https://browse.dgit.debian.org/mutter.git/tree/data/dbus-interfaces/org.gnome.Mutter.DisplayConfig.xml), [kernel DRM/KMS](https://docs.kernel.org/gpu/drm-kms.html). All indexed; probe installed Fedora kernel, GNOME/Mutter and GPU drivers before naming effective bindings. Do not use raw KMS writes while compositor owns the display. Use versioned read-only introspection first. No live host modifications.

### Reference capture grid (all unexecuted)
- Internal display: default, larger text, more space, 1x/2x/fractional target scales; record logical and physical dimensions, compositor viewport, text clipping, cursor and border widths.
- Mixed outputs: same/different scales and refresh, primary swap, mirror/extend, vertical arrangement, disconnect during drag/fullscreen, reconnect after sleep, failed mode; record exact window and Space assignment.
- Color: SDR/HDR supported and unsupported, profiles, light/dark, bright/dim backgrounds, Night Shift transitions, ambient sensor presence, reduced transparency and increased contrast. Native PNG alone cannot establish HDR luminance: calibrated photometer or suitable capture metadata needed.
- Motion: fixed refresh and VRR separately; timestamp presentation, input-to-photon latency, longest stall, dropped intervals, GPU/CPU load. Check menu opening, hover, window dragging, scrolling, Dock magnification and workspace switch under matched workloads.
- Failure: stale generation, monitor removed mid-confirmation, unsupported mode, lost color service, GPU fallback, suspend/resume. Require rollback to reachable desktop.

## 4. Benchmark evidence and limitations
Record actual sources, conditions and units. Do not combine data from different Macs or OS builds into one purported OS result.

| Source | Observed result | Valid interpretation |
|---|---|---|
| [Ars Technica storage comparison](https://arstechnica.com/gadgets/2026/09/macos-27-golden-gate-the-ars-technica-review/), table | M1 Air, 16 GB RAM, 1 TB SSD; AI enabled: Tahoe 26.6.2 38.64 GB vs Golden Gate 27.0 beta 7 42.92 GB all volumes; delta +4.28 GB | Storage only, not RAM, speed or stable 27.2.1. |
| [Notebookcheck M5 Air](https://www.notebookcheck.net/Insane-performance-and-efficiency-without-fans-Apple-MacBook-Air-13-M5-Entry-Review.1242707.0.html), WebXPRT 4 table | M5 Air 374 points, M4 Air 345 points | Different hardware; March 2026 before Golden Gate, not OS delta. |
| [MacStories performance](https://www.macstories.net/stories/macos-27-the-macstories-review/10/) | Reviewer noticed faster launches, network browsing, search, transfers and smoother movement on M1 Max/M4 Max hardware | Qualitative observation explicitly not controlled benchmark. |
| [Notebookcheck M5 Pro](https://www.notebookcheck.net/Apple-MacBook-Pro-M5-2025-review-The-fastest-single-core-performance-in-the-world.1144391.0.html) | Indexed device tests include display response/PWM and power | Pre-27 hardware dataset; extract conditions before use. |
| [ComputerBase comparison](https://www.computerbase.de/artikel/prozessoren/apple-m6-m5-m4-m3-m2-m1-benchmarks.99501/) | Indexed comparison includes 27 on M6 and 26 on other devices | OS and chip are confounded; no causal OS claim. |

For actual Fedora goals, use matched hardware and workload A/B for stock vs customized; Mac reference is a separate machine/OS profile. Record cold/warm startup, first interactive response, search first-result latency, directory enumeration, window presentation trace, CPU load, PSS/system available RAM, GPU residency, watts/Wh, brightness, refresh, battery charge and thermal state. At least five runs; report distributions, failed runs and uncertainty. Keep the prior 800 MiB whole-system Linux target provisional. No claimed battery/runtime parity.

## 5. Remaining
Need native stable 26B131 captures and same-device tests; exact binary URLs for gallery entries; exhaustive app state graphs and settings child pages; direct Apple display page retry, additional hardware, services, privacy and ecosystem details; independent review. All acceptance states OPEN.
