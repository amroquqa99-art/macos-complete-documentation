# G27-18 — Visual measurement, image references and source audit

**Inherited target:** macOS 27.2.1 / build 26B131. This baseline is inherited from the atlas and was not reverified on native hardware in this round. The candidate Linux target remains Fedora 45 / GNOME / Mutter / Wayland; it was not live-probed.

## Executive finding

Apple publishes a macOS 27 UI Kit for Figma and Sketch. Its June 23, 2026 announcement lists Liquid Glass updates, expanded component and state support, names aligned with code, improved resizing, and macOS Dark Mode. The current Apple Design Resources page links the two kits. The thumbnail below is an official design-kit preview, **not a screenshot of the running OS**.

- [Apple Design Resources](https://developer.apple.com/design/resources/)
- [Apple announcement: design kits for macOS 27](https://developer.apple.com/news/?id=e2lxw9l1)
- [Figma macOS 27 UI Kit](https://www.figma.com/community/file/1651309434229735362/macos-27)
- [Sketch macOS 27 UI Kit](https://www.sketch.com/s/57153a31-3379-4737-8ac6-dbfd6525f052)
- [Exact Apple UI Kit thumbnail PNG](https://developer.apple.com/design/resources/images/thumbnails/Thumbnail-UIKit-macOS27_2x.png)

## Corrected gallery evidence

A previous batch registered 156 labels against the route [512 Pixels macOS 27 Golden Gate](https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/). Direct retrieval of that target route did not succeed. The currently visible [parent screenshot library](https://512pixels.net/projects/aqua-screenshot-library/) lists macOS 26 Tahoe as its newest section, not macOS 27. The [comparison tool](https://512pixels.net/projects/aqua-screenshot-library/compare/) is useful for historical changes but explicitly says results may be imperfect.

**Correction:** all 156 entries remain catalogued selectors for possible future resolution; they are not 156 retrieved images. Verified image count from this gallery route is zero. They must not be used as macOS 27 evidence until the exact page, original media URL, binary, MIME type, dimensions, digest and provenance have been checked. The offline resolver in [resolve_g27_gallery.py](21_EVIDENCE_LIBRARY/resolve_g27_gallery.py) remains conservative and requires saved publisher HTML; it does not guess URLs or download media.

## Exact image references

The existing 15 direct editorial image links are listed below. These are useful visual leads, not calibrated captures: most are editorial screenshots or composites, their exact point build and display scale are unknown, and some compare macOS 26 with 27.

- [menus](https://cdn.macstories.net/images/uploads/2026/09/12/download-1789223230153-5996c7aeb0.png) — `shell.application-menus, visual.iconography, shell.menu-bar, app.preview`; Tahoe vs 27 Preview File menu; compare separators, disabled items, glyph density and selection. Composite, scale unknown.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [glass](https://cdn.macstories.net/images/uploads/2026/09/12/liquid-glass-slider-comparison-1789219103054-3a50da3f6a.png) — `visual.liquid-glass, visual.opacity, visual.transparency, visual.blur, window.toolbar, app.system-settings`; Three transparency slider positions; rendered preview, not calibrated alpha.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [photos-toolbar](https://cdn.macstories.net/images/uploads/2026/09/12/photos-toolbar-tahoe-golden-gate-1789224483885-d740064450.png) — `app.photos, window.toolbar, visual.visual-hierarchy, window.traffic-lights`; Stacked Photos comparison; different content, structural only.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [finder-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/two-windows-gg-tahoe-6c.jpg?quality=90&ssl=1&w=1380) — `app.finder, window.toolbar, window.title-bar, visual.corner-radii, visual.iconography`; Finder window comparison; compressed crop.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [photos-windows](https://i0.wp.com/sixcolors.com/wp-content/uploads/2026/09/photos-compare-tahoe-gg-6c.jpg?quality=90&ssl=1&w=1380) — `app.photos, window.toolbar, visual.depth`; Photos 26/27 toolbar and sidebar comparison; compressed crop.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [ask-siri](https://images.macrumors.com/t/P_erTa0tR8ku-_oeZMFBlSdH8E0%3D/400x0/article-new/2026/09/ask-siri-or-search.jpg?lossy=) — `shell.spotlight, app.siri, ecosystem.siri`; Search or Ask; 400px derivative; eligibility separate.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [appearance](https://images.macrumors.com/t/pAlhrUChLSidaD15haI6QV_YAAc%3D/400x0/article-new/2026/09/liquid-glass-slider.jpg?lossy=) — `app.system-settings, visual.dark-appearance, visual.liquid-glass`; Dark Appearance; annotated derivative.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [visual-intelligence](https://images.macrumors.com/t/550VYcnNAEUviazU2rP_qljTs9k%3D/400x0/article-new/2026/09/visual-intelligence-macos.jpg?lossy=) — `ecosystem.visual-intelligence, shell.system-overlays`; Screen selection and contextual actions; derivative.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [displays](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-72307-pm2x-1789255418656-aba6d25239.png) — `hw.external-displays, hw.display-scaling, hw.adaptive-refresh-rate, window.multiple-displays, app.system-settings`; Two displays, scale previews, color profile, 120 Hz, rotation, TV, Night Shift.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [dock-background](https://cdn.macstories.net/images/uploads/2026/09/12/untitled-18-1789255842646-e6a6d1131b.png) — `shell.dock, shell.dock-tiles, service.background-tasks, edge.close-vs-quit`; Dark vs light-gray Dock indicators; exact colors unknown.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [intel-warning](https://cdn.macstories.net/images/uploads/2026/09/12/codex-image-sep-12-2026-07-40-00-pm-1789256432313-012650677e.png) — `app.system-settings, arch.dyld, window.modal-windows`; Warning listing Intel apps; precise build unknown.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [network-finder](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-43645-pm2x-1789245518143-c153b2b818.png) — `app.finder, hw.wi-fi, fs.hierarchy`; Network Finder listing; cannot quantify speed.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [spotlight-results](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-42054-pm2x-1789244723349-ec2e3419c2.png) — `shell.spotlight, fs.spotlight-indexing, visual.selection-styles`; Dark results, filter chips and multiple apps; redact personal content in derivatives.; 27 release-era; exact point build unknown; some comparisons include 26; calibrated: no
- [finder-sidebar-27](https://cdn.macstories.net/images/uploads/2026/09/12/finder-sidebars-tahoe-golden-gate-1789225084243-d4ced91963.png) — `app.finder, window.toolbar, visual.selection-styles, visual.depth`; Finder sidebar comparison: edge-attached sidebar and selection treatment. Prior Deep Research directly inspected; current session not re-opened.; 27 release-era, exact point build unknown; calibrated: no
- [siri-voice-controls](https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-23120-pm2x-1789237970380-0685af759f.png) — `app.siri, ecosystem.siri, app.system-settings`; Voice controls with accent, pace and expressivity; eligibility conditional. Prior Deep Research directly inspected; current session not re-opened.; 27 release-era, exact point build unknown; calibrated: no

Additional image links registered in this round:

- [Official macOS 27 UI Kit preview](https://developer.apple.com/design/resources/images/thumbnails/Thumbnail-UIKit-macOS27_2x.png) — Apple source; UI-kit preview only, not native desktop capture.
- [App Store icon preview](https://github.com/ljmng7/macOS27-system-icons/blob/main/assets/App%20Store.png) — GitHub binary path verified; blob SHA `b3f8595ebd8b92f946010bd29a32aea80c3c0d7a`; image content not inspected.
- [Maps icon preview](https://github.com/ljmng7/macOS27-system-icons/blob/main/assets/Maps.png) — GitHub binary path verified; blob SHA `e1485a67f6f4f09624db3a13a25e4a9815947351`; image content not inspected.
- [Siri icon preview](https://github.com/ljmng7/macOS27-system-icons/blob/main/assets/Siri.png) — GitHub binary path verified; blob SHA `f66401cded8d2d780840b8f1b3d91fb42a619102`; image content not inspected.
- [49 extracted .icon packages](https://github.com/ljmng7/macOS27-system-icons/tree/main/Application%20Icons) — reconstructed package collection, not original Apple source.

The [machine-readable visual reference registry](23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) contains all 19 exact image links, source IDs, component mappings, evidence classes, calibration state and the 156-selector correction.

## External project review

| Project | What it contributes | Assessment |
|---|---|---|
| [Apple Design System Catalog](https://github.com/mjmirza/apple-design-system) | Searchable catalog of Apple components, foundations, patterns, resources and asset names | Useful discovery index only. Verify every claim against Apple. |
| [512 Pixels Screenshot Library](https://512pixels.net/projects/aqua-screenshot-library/) | Historical screenshots and cross-version comparison | Useful for history; not a current macOS 27 screenshot source. |
| [macOS 27 System Icons](https://github.com/ljmng7/macOS27-system-icons) | 49 extracted icon packages and three preview PNGs | Link-only icon reference; repository warns reconstructed packages may differ from original Icon Composer sources. |
| [pyguitest](https://github.com/ctrondlp/pyguitest) | Screenshot, accessibility-tree, input and window automation with GNOME/KDE/Hyprland/macOS providers | Most promising test-harness candidate, but beta. Its validation reports one Mac 26 machine, not macOS 27. GPL-2.0-or-later. Not installed or run. |
| [Naturo](https://github.com/AcePeak/naturo) | Desktop automation for AI agents | Not suitable now: Windows is the full platform; macOS is coming soon and Linux is a placeholder. |
| [Visual Regression Scanner](https://github.com/michaelblaess/visual-regression-scanner) | Playwright screenshot and pixel-diff reports | Web-page tool, not native desktop capture. Borrow the comparison/reporting idea only. |
| [Mac Icon Extractor](https://github.com/Clayton630/Mac-Icon-Extracor) | Generates .icon packages from installed Mac apps | macOS-only; future reference-Mac extraction candidate, not usable on Fedora. |

### Important licensing and tooling caveats

The third-party Apple Design System Catalog has a material licensing inconsistency: README badges claim MIT for code and CC BY 4.0 for docs, while its actual `LICENSE` says OpenRoots Agent License 2.3 and `NOTICE` says OpenRoots Agent License 1.0. Its `CREDITS.md` also explains that Apple UI kits, fonts and SF Symbols are licensed assets and describes a restriction to mockups for software running on Apple operating systems. Do not ingest the catalog as a licensed training corpus, mirror its contents, bundle Apple assets into Linux, or assume reuse rights until the maintainer resolves the mismatch and Apple's own terms are reviewed.

Its DMG enumeration and local gallery scripts use `hdiutil`, so they are macOS-specific rather than Fedora-ready. The downloader includes speculative URL probes and no SHA-256/signature verification. No script was executed.

There is also an official naming discrepancy worth preserving: Apple's What's New page lists **SF Symbols 8 beta** (June 8, 2026), while the current Design Resources page labels its download **SF Symbols 27**. The exact downloaded app/package metadata must decide the version; do not silently normalize the two labels.

## Measurable references from Apple HIG and AppKit

### Typography

Apple's current Typography HIG lists macOS default text size as **13 pt** and minimum as **10 pt**. Its built-in style reference is:

| Style | Weight | Size | Line height | Emphasized weight |
|---|---|---:|---:|---|
| Large Title | Regular | 26 pt | 32 pt | Bold |
| Title 1 | Regular | 22 pt | 26 pt | Bold |
| Title 2 | Regular | 17 pt | 22 pt | Bold |
| Title 3 | Regular | 15 pt | 20 pt | Semibold |
| Headline | Bold | 13 pt | 16 pt | Heavy |
| Body | Regular | 13 pt | 16 pt | Semibold |
| Callout | Regular | 12 pt | 15 pt | Semibold |
| Subheadline | Regular | 11 pt | 14 pt | Semibold |
| Footnote | Regular | 10 pt | 13 pt | Semibold |
| Caption 1 | Regular | 10 pt | 13 pt | Medium |
| Caption 2 | Medium | 10 pt | 13 pt | Semibold |

Apple notes these point sizes are based on 144 ppi for @2x designs. This is a HIG style reference, not proof every system application uses these exact styles or that the current system's rendered glyph metrics equal these values.

- [Apple Typography HIG](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Apple Fonts](https://developer.apple.com/fonts/) — link only; do not redistribute font files.
- [SF Symbols](https://developer.apple.com/sf-symbols/) — link only; verify package version and license.

### Points, backing pixels and displays

AppKit provides coordinate conversion between window points and backing pixels. The backing scale factor is 2.0 for high-resolution scaled modes and 1.0 otherwise. It is **not** physical pixel density and must not be used as a layout constant. Record both logical point bounds and backing-pixel bounds, plus the display mode and profile. Use `convertToBacking` / `convertFromBacking` to reconcile coordinate systems.

- [NSWindow](https://developer.apple.com/documentation/appkit/nswindow)
- [backingScaleFactor](https://developer.apple.com/documentation/appkit/nswindow/backingscalefactor)

### Materials, colors and motion

Apple distinguishes Liquid Glass as a functional layer for controls/navigation from standard materials used to structure content. The regular variant prioritizes legibility; clear is for visually rich backdrops. Material and vibrancy behavior can change with appearance and accessibility settings. Do not reverse-engineer a fixed alpha or blur radius from one screenshot.

System colors are semantic and dynamic; do not hard-code a sampled RGB value as a universal token. Test Light/Dark, increased contrast, reduced transparency and actual display ICC profiles.

Motion should follow input and purpose. Apple documents a more pronounced Liquid Glass response for direct touch than for trackpad, and recommends purposeful, brief, optional and cancelable motion. Do not invent timing values from static screenshots.

- [Materials HIG](https://developer.apple.com/design/human-interface-guidelines/materials)
- [Color HIG](https://developer.apple.com/design/human-interface-guidelines/color)
- [Layout HIG](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Motion HIG](https://developer.apple.com/design/human-interface-guidelines/motion)
- [NSVisualEffectView](https://developer.apple.com/documentation/appkit/nsvisualeffectview)

## Capture and measurement protocol

The companion [machine-readable protocol](23_DESIGN_TOKENS/g27-18-measurement-protocol.json) defines 45 proposed fixtures. All reference captures, target captures, geometry, color samples and motion traces are null; acceptance is OPEN.

1. **Freeze the environment.** Record exact OS build, app bundle/version, Mac model, display model, native and logical resolution, scaling mode, backing scale, refresh/VRR, ICC profile, brightness, True Tone/Night Shift, appearance, accent, Liquid Glass setting, Reduce Transparency, Increase Contrast, Reduce Motion, locale, direction and input device.
2. **Capture losslessly.** Preserve original PNG bytes, dimensions, ICC profile and SHA-256. Never resize, recompress or crop the master capture. Store a separate documented crop only for analysis.
3. **Control the scene.** Use synthetic files and text, fixed wallpaper, fixed window positions and known background patterns. Capture active/inactive, idle/hover/pressed/selected/disabled states independently.
4. **Measure geometry in two coordinate systems.** Record points and backing pixels, window frame versus content, title/toolbar, sidebar, padding, margins, hitboxes, radii, baselines and line boxes. Keep the scale conversion explicit.
5. **Measure color and materials under controlled backgrounds.** Use neutral solids, gradients, fine text, high-frequency patterns and photos. Record ICC profile and sample coordinates. Separate foreground color, background transfer, blur, tint, contrast and accessibility fallback. Do not infer a blur kernel from one composite image.
6. **Measure shadows in isolation.** Capture one window against a controlled backdrop; record bounds, offset, falloff, clipping and occlusion. A wallpaper screenshot with multiple windows is not sufficient to identify shadow parameters.
7. **Measure motion as a trace.** Record input timestamps, presentation timestamps, frame intervals, cancellation/interruption and p50/p95/p99. A still image cannot prove animation duration, easing or frame pacing.
8. **Compare only equivalent captures.** Pixel diff requires same build, hardware, display scale, ICC profile, window state, content and capture path. Run geometry/edge comparison separately from color comparison. Perceptual scores are supplementary and cannot override geometry/accessibility failures.

### Acceptance gates

- Every image has a verified source URL, MIME type, original dimensions, SHA-256, capture scope and rights note.
- Every numeric token has a measured reference, measurement method, sample count and uncertainty.
- Every visual fixture has a reference and target capture under matching conditions.
- No selector-only gallery entry counts as a visual.
- No Apple licensed asset is copied into the Linux build without a clear license basis.
- Independent reviewer checks provenance, coordinate conversion, image masks and comparison results.
- All failures and unsupported states remain explicit; no estimated value is promoted to VERIFIED.

## Current status

- 390 canonical components remain catalogued.
- 35 new source records and 15 claims were added in this round.
- 52 component records now reference G27-18 evidence.
- 15 existing direct editorial images plus 4 new image links are indexed.
- 156 old gallery selectors are explicitly unverified; zero binaries resolved from that route.
- 45 measurement fixtures proposed; 0 reference captures, 0 target captures, 0 accepted.
- No Mac hardware, D_AI runtime, native screenshot capture or independent reviewer was available in this round.
- No user machine or system settings were changed.

[Source directory](21_EVIDENCE_LIBRARY/g27-source-directory.json) · [Visual links and route audit](21_EVIDENCE_LIBRARY/g27-visual-links.json) · [Typed evidence graph](21_EVIDENCE_LIBRARY/g27-typed-evidence.json)
