# G27-04 — Visual, motion and rendering contracts

Deep Research report integrated 2026-12-01; scope macOS 27.2.1 / 26B131. This is an engineering specification, not measured parity. The original research session had no GitHub write access. This integration uses its source evidence plus targeted rechecks. All acceptance states remain OPEN.

## Evidence boundaries

Existing official claims are reused, not duplicated: g27.diffusion, g27.preference, g27.window-radius, g27.concentric, g27.layered-icons, g27.scroll-edge, g27.sidebar, g27.interactive-glass; visual.l07b-lensing, visual.l07b-shadow-context, visual.l07b-size-adaptation, visual.l07b-focus, visual.l07b-backdrop-domain, visual.l07b-vibrancy-inheritance, visual.l07b-clear-dimming; motion.scroll-elasticity and motion.scroll-momentum. L07b design principles from 2025 are inherited guidance, not fresh 27.2.1 measurements. Conditional 35% dimming guidance is not a universal glass opacity.

New claim IDs: g27-04.show-borders, g27-04.horizontal-auto, g27-04.gtk-scroll-events, g27-04.gtk-touchscreen, g27-04.gtk-snapshot, g27-04.qt-shader-fallback. Apple API search excerpts were usable but direct retrieval was cache miss/JS-only. GTK and Qt pages were directly read; observed documentation versions differ from target host versions. Fedora package search shows 51.1-1.fc45; the older cached overview showed Rawhide beta. Do not assert the installed host version. No new numerical Apple constants. D_AI is an organizational reference; no delegation runtime executed.

## Surface contracts and capture variants

| Surface | Semantic roles | Capture variants |
|---|---|---|
| Window chrome | corner, border, elevation, title | active/inactive, tiled/fullscreen, different displays |
| Sidebar | behind-window vs in-window backdrop, selection, foreground | scroll, focus, selection, clear/tinted |
| Toolbar | floating material, scroll edge, control cluster | underlap, hover, press, disabled, overflow |
| Dock | backdrop, icon projection, indicator, tooltip | magnification, edge reveal, reorder, background app |
| Menu/popover | backdrop, edge, shadow, foreground, focus | submenu, opening/closing, keyboard, notch |
| Glass button | shape, hit region, feedback, focus | hover, press, drag away, release, cancel |
| Icon | original/licensed layers, mask, badge | appearance, tint, selection, scale |
| Notifications/widgets | material, stack, layout and transitions | grouped, busy, offline, clear, reveal |
| Scroll/workspace | position, velocity, overscroll, transition | wheel, trackpad, nested, reverse, cancel |
| Typography/display | semantic text role, metrics, raster scale | RTL, fallback, light/dark, 1x/2x/fractional, refresh |

All applicable surfaces additionally test Reduce Motion, Reduce Transparency, Increase Contrast and independent Show Borders. A global preference changes semantic appearance; it must not silently change action identity or hit target. For unrelated settings record N/A with rationale.

## Independent rendering architecture

1. Choose semantic surface and settings; determine authorized backdrop domain (app-local, compositor-owned or unavailable). Never screen-capture private windows as a workaround.
2. Bound sampling region and damage tracking, optional downsampling, diffusion and local luminance analysis; optional distortion/refraction.
3. Apply semantic tint, edge treatment, specular response, elevation and legible foreground. Preserve distinct border and focus roles.
4. Resolve accessibility preferences before allocating expensive passes. Composite with defined color space, premultiplied alpha and logical/device-scale conversion. Invalidate on damage, focus, settings or display change; never sample stale protected textures.
5. Present with actual frame feedback where supported. Keep GPU textures in their owning domain and avoid per-frame CPU readbacks; bound caches, release on disable/session lock/device loss. No idle continuous repaint without a visible animation or damage.

GNOME Shell/Clutter owns shell surfaces; GTK/GSK and Qt Quick own application-local scenes. Shared semantic tokens, separate renderer adapters. Candidate downstream Mutter patch only if measured feasibility shows compositor cooperation is necessary; first investigate supported protocols, including background effect, and probe availability. No claim this protocol exposes arbitrary foreign pixels. Isolate patch behind feature flag, pinned source revision, nested test session, clean rollback. Qt software backend or failed shader, missing compositor capability, denied sampling: semantic opaque fallback, no fabricated transparency. Native controls must remain usable. CSS-only cannot be assumed to implement cross-surface refraction or physics. Never install conflicting compositor owners.

Quality degradation candidate: full → reduced (less sampling/refraction/specular work) → opaque. Maintain legibility, input response, focus and accessibility; no silent toggling of user settings. Use hysteresis after sustained misses; budget numbers must be calibrated, not Apple's. A failure/permission revocation must discard backdrop resources immediately.

## Independent motion model

Track generation, owner, target, current position, velocity and clock. Interruption begins at current state, not original start. On cancel restore the prior logical state exactly once; settle visual position continuously. Separate logical scroll bounds from visual elastic displacement; independent axis elasticity. Wheel steps are discrete; touchpad deltas and release velocity are continuous, verify units and device; never add momentum twice. Nested scrolling has one owner per axis and transfers residual deltas under an explicit policy. Candidate equations may use exponential decay and a damped spring, fitted later; exact Apple functions, thresholds, constants, timing and handoff remain UNKNOWN. Reduce Motion uses a nonmoving or reduced transition without losing feedback. Stop frame callbacks when settled or unmounted. Do not bind integration to fixed 60Hz step count.

## G27-05 reproducible capture protocol (not run)

Create a manifest per configuration: exact OS/build, device/GPU/driver, monitor identity and physical/logical resolution, scale/refresh/VRR, color profile/HDR, thermal/power state, locale, accessibility and appearance settings, app/version, event source and clock, software versions and commit. Record lossless synthetic-backdrop screenshots, high-speed external input/response video where feasible, presented timestamps and discarded feedback, event trace, raw file SHA-256, sample counts and uncertainty. No private content or credentials. Use at least five repeated runs; distinguish warm/cold and ordinary/stressed conditions.

For each surface use known flat/gradient/checker/text backgrounds, compare at fixed geometry with normal/focus/hover/pressed and applicable accessibility variants. Fit edge spread, contrast, shadow profiles, optical displacement and text metrics against paired captures; report uncertainty and out-of-sample error. Capture motion reversal, drag-away, release, cancel, re-entry, nested scrolling and display disconnect. Track actual presentation feedback, not timer ticks; input and presentation clocks require validated correlation or calibrated external video. Report p50/p95/p99 intervals, longest stall, missed interval fraction, discarded submissions, CPU/GPU time, PSS/VRAM, idle wakeups, startup and energy when measurable. Compare stock Linux against modified Linux on the same host, and behavior against Mac separately. Fixed-refresh candidate budget from G27 plan remains provisional; VRR requires separate cadence analysis. No absolute cross-architecture power equivalence.

Reference token register: [g27-reference-calibration.json](23_DESIGN_TOKENS/g27-reference-calibration.json). All 43 reference entries are UNKNOWN/null. Before promoting any entry, attach raw capture digest, configuration, method, sample count, uncertainty and independent review. Candidate tuning belongs in a separate file. Acceptance requires real captures and observed target adapter, not unit tests. G27-05 hardware capture remains blocked; proceed with documentary P0 coverage independently, then integrate calibration evidence once available.

Sources: [WWDC26](https://developer.apple.com/videos/play/wwdc2026/102/?id=506), [AppKit 27](https://developer.apple.com/videos/play/wwdc2026/289/?time=0), [GTK event controller](https://docs.gtk.org/gtk4/class.EventControllerScroll.html), [GTK blur](https://docs.gtk.org/gtk4/method.Snapshot.push_blur.html), [Qt shader](https://doc.qt.io/qt-6/qml-qtquick-shadereffect.html), [presentation protocol](https://wayland.app/protocols/presentation-time). See registry for claim scope and access status.
