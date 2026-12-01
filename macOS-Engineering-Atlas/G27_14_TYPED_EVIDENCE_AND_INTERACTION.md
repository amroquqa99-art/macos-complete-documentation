# G27-14 — Typed evidence and interaction contract / أدلة مصنفة وعقود التفاعل

Reference: 27.2.1 / 26B131. The Deep Research report dated 2026-12-01 confirmed this baseline from Apple Developer and security releases. It returned research findings but did not write to GitHub. This integration reconstructs the relevant records from the visible report, not the unavailable original delta files. No live reference/target capture or independent human review.

## Read in order

1. [Existing component catalog](28_COVERAGE_MATRIX/components.csv).
2. [Typed evidence graph](21_EVIDENCE_LIBRARY/g27-typed-evidence.json) — nonexclusive provisional requirements and precisely scoped claims.
3. [Source directory](21_EVIDENCE_LIBRARY/g27-source-directory.json), [visual links](21_EVIDENCE_LIBRARY/g27-visual-links.json), and [component routes](21_EVIDENCE_LIBRARY/g27-component-evidence.json).
4. Existing component records, acceptance matrix and reference capture kit. A source or a proposed fixture does not close an empirical acceptance gate.

## Evidence classes

Visual: native-scale image/frames with device, build, display scale, appearance, color space, state, source, license and digest where retention is permitted.
Behavior: input/action, precondition, state transition, resulting state, cancellation/reversal, focus and persistence.
Architecture: public API, pinned open source, trace, service boundary, permission and failure semantics.
Instrumented: workload, hardware, build, temperature, power mode, sampling interval, units, repetitions and uncertainty.
Multiple types can apply to one component. Family classification plus explicit overrides is provisional and must be reviewed record by record. A nonvisual subsystem is not failed for lack of an image. A screenshot alone is never enough to close behavioral parity.

| Requirement | Component count |
|---|---:|
| Visual | 248 |
| Behavior | 309 |
| Architecture | 111 |
| Instrumented | 145 |
| Visual required, no indexed image | 133 |
| Visual not primary | 130 |
| Empirically accepted | 0 |

Counts overlap. The legacy 263 with no visual link includes 130 where visual evidence is not currently primary. This is an improved work queue, not an increase in calibrated coverage. 15 direct editorial links and 155 named selectors; still 37 components with direct editorial images and 78 with selector-only references. All 378 acceptance states OPEN.

## New verified guidance and proposed Linux translation

Official [WWDC26 Modernize your AppKit app](https://developer.apple.com/videos/play/wwdc2026/289/) transcript directly re-read in integration. Apple [Materials](https://developer.apple.com/design/human-interface-guidelines/materials) and [RTL guidance](https://developer.apple.com/design/human-interface-guidelines/right-to-left) checked through indexed text because direct JS pages did not expose content. Additional accessibility, display and hardware values are transcribed from the Deep Research report and remain indexed evidence rather than independently measured observations.

| Domain | Source/locator | Engineering handoff and proposed test |
|---|---|---|
| Edge-attached sidebar | WWDC 14:24 | Edge-to-edge container, selected semibold label, content behind sidebar; compare with same content at two scales. |
| Scroll edge | WWDC 14:24 | Automatic edge style when title floats; verify overlapping scroll content without readability regressions. |
| Interactive glass | WWDC 14:24–15:41 | Subtle press rebound only for eligible controls; release outside cancels; preserve focus and final state when interrupted. No invented spring coefficients. |
| Nested corners | WWDC 15:41 | Use semantic parent-relative corner geometry with minimum radius; reference numeric radii unknown. |
| Material | HIG clear material | Optional 0.35 opacity dark dimming over bright content; do not use as global dock/menu alpha or universal measured token. |
| Text selection | WWDC 3:52 | Bidirectional selection and drag in custom views; test mixed Arabic/English, combining marks and selection reversal. |
| Hit testing | WWDC 4:26–5:51 | Transparent noninteractive overlays must not steal underlying clicks; test pointer and keyboard focus separately. |
| Status items | WWDC 5:51 | Return invokes action; expanded interface session owns visibility/focus; test menu dismissal and focus transfer. |
| Restoration | WWDC 9:55 | Persistent stable IDs and versioned state, invalidation, completion on failure; do not duplicate document contents. |
| Quit | WWDC 9:08 | Preserve unsaved-data barriers; noncritical modals must not block termination indefinitely. |

Linux handoff: implement independent equivalents through toolkit/compositor events and existing session services rather than attempting Apple API binaries. Cache semantic state; avoid per-frame polling, duplicated compositor layers and redundant backdrop sampling. Before selecting bindings pin installed GNOME/Mutter/GTK and driver versions. Validate keyboard, pointer, accessibility, RTL and performance before acceptance.

## Test matrix (proposal, not executed)

For each eligible visual/behavioral surface capture default light/dark, increased contrast, reduced transparency, reduced motion, and each pair of accessibility toggles that may interact. Use English/Arabic/Hebrew and mixed-direction text, native scale and mixed-monitor scale. Repeat pointer entry/exit, click/release inside/outside, keyboard activation, focus loss, rapid repeated input, cancellation and output disconnect during animation. Validate observable state even when motion suppressed. Keep logical geometry independent from physical pixels and output profile. Do not infer timing from static screenshots.

## Device profile and performance

The [Apple MacBook Pro 14 M6 specifications](https://support.apple.com/en-us/148300) and [Notebookcheck November 26 review](https://www.notebookcheck.net/Apple-MacBook-Pro-14-M6-Review-No-OLED-but-the-best-single-core-performance.1458776.0.html) are indexed findings from the report. Reported values: 3024x1964, 254 ppi, up to 120 Hz, sustained 1000 nit and peak HDR 1600 nit; Wi-Fi battery tests 1105 and 345 minutes (maximum-brightness case). Model-specific and workload-dependent. Exact OS build and full independent test conditions are not established in this integration; no causal OS comparison or Fedora battery estimate. Keep whole-system 800 MiB idle RAM target provisional and separate from Mac hardware observations.

## Visual and provenance gaps

Two direct editorial URLs from the prior research report integrated: Finder sidebars and Siri voice settings. No change to the number of components covered; these expand states for previously covered components. Current re-fetch of parent pages 3/8/11 returned cache misses. Reminders image URL is recorded below as a candidate until its parent locator is confirmed; Apple marketing image and beta comparisons must be labeled separately rather than promoted to stable reference. No actual binary download, dimensions, digests or 26B131 calibration. The 512 Pixels gallery's 155 named selectors still require actual DOM/media resolution; no guessed URLs.

- Reminders candidate: https://cdn.macstories.net/images/uploads/2026/09/12/cleanshot-2026-09-12-at-45742-pm2x-1789246739009-3593d8a404.png — prior report observed image; parent locator unconfirmed; app.reminders exists in catalog.
- Marketing illustration: https://www.apple.com/newsroom/images/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/article/Apple-Siri-AI-conversation-01_big.jpg.large_2x.jpg — official press illustration; not calibration.
- MacStories page 12 still inaccessible (cache miss); do not claim all chapters read.
- Release notes with changes=l_2 currently resolves to a cached page titled Beta 4 with no body. Do not use this response as final-release proof for NSRefreshController or linked-SDK changes; recheck canonical final notes.
- Need actual reference hardware, complete guide child-page inventory, app state detail, security permission flows, native image extraction and instrumented benchmark evidence.

Next priority: reliable gallery extraction and direct app/Settings state contracts; retain failures explicitly. No user-host change or D_AI runtime invoked.
