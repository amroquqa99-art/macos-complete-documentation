# `window.resize` — Window resizing

**Scope / النطاق:** manual resize and AppKit frame constraints / التحجيم اليدوي وحدود إطار AppKit.

| Aspect | العربية / English |
|---|---|
| Eligibility | `resizable` يسمح بتحجيم المستخدم؛ دليل Apple يذكر سحب الحواف للنوافذ المدعومة. / The style permits user resizing; edge drag is a documented entry point. |
| Constraints | `minSize` و`maxSize` للإطار بما فيه شريط العنوان. Apple تستثني `setFrame(_:display:)` ونسخته ذات `animate` من إنفاذ حدود الإطار الموصوفة؛ لا تعمّم على كل طرق التحجيم. / Frame constraints include the title bar and have documented API exceptions. |
| Edge | افصل الحد الأدنى للمحتوى عن الإطار، واختبر الاقتراب من نافذة مجاورة، والتحجيم عبر شاشة مختلفة المقياس. / Separate frame/content limits and test adjacency and mixed scales. |
| Translation | مرّر القيود مع وحداتها وافصل التحجيم التفاعلي عن ضبط الإطار البرمجي. / Keep interactive constraints separate from programmatic frame assignment. |
| Verification | `WIN-17`: جرّب إطارًا غير قابل للتحجيم، ثم نافذة بحدود ثابتة وطريقة ضبط مستثناة. / Compare style eligibility, frame bounds and an exempt setter. |

**Evidence / الدليل:** `windows.resize-constraints`, `apple.windows.guide`; thresholds and interpolation unmeasured / العتبات والاستيفاء غير مقاسين.

## L06 — Resize policy and live transaction / سياسة التحجيم ومعاملة السحب

Public API contracts, not a measured 26B131 implementation. / عقود واجهة برمجية عامة وليست قياسات للبناء المرجعي.

| Rule | Documented behavior | Evidence |
|---|---|---|
| Frame ratio vs frame increments | Setting either cancels the other. Interactive and programmatic geometry differ. | `windows.l06-ratio`, `windows.l06-increments` |
| Content ratio | Content constraints use the content rectangle, not the title-bar-inclusive frame. Content ratio overrides frame ratio; the documented unset value is (0,0). | `windows.l06-content-ratio` |
| Content increments | Content increments override frame increments. | `windows.l06-content-increments` |
| Delegate decision | Frame min/max are already applied when the resize delegate receives the proposed size. It may return the current size to decline or a different size. Do not claim the documented callback applies to every programmatic setter. | `windows.l06-delegate` |
| Live boundaries | A start callback, end callback and read-only live-resize flag exist, with API availability listed from 10.6. | `windows.l06-live-start`, `windows.l06-live-end`, `windows.l06-live-flag` |

**Unknown:** mixed content-ratio/frame-increments or content-increments/frame-ratio precedence, step origin and rounding, pixel snapping across mixed-DPI outputs, edge magnetism thresholds, callback count/order relative to compositor commits, cancellation and accessibility deltas. Do not extrapolate a total priority order from the two documented pairwise rules.

[Executable independent policy model](../26_INTERACTIVE_EXAMPLES/resize_policy.py) · [Contract tests](../25_TEST_SCENARIOS/test_resize_policy.py) · [Reference fixtures](../25_TEST_SCENARIOS/window-management.md#l06--resize-policy-fixtures).

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.toolbar-overflow`: macOS automatically moves toolbar items that no longer fit into system overflow. Do not add a manual overflow menu; preserve essential leading/trailing items and test resize thresholds and customization.
- `g27-19.window-titlebar-api`: AppKit exposes standard close/minimize/zoom/full-screen buttons, title visibility, titlebar accessories and window frame coordinates. The frame includes the titlebar; standardWindowButton may return nil for unsupported button types.
- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.
- `g27-19.toolbar-item-groups`: NSToolbarItemGroup subitems are attached and dragged as a single item; the system adapts presentation to available space/settings, and a subitem action takes precedence over the group action.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.iphone-mirroring-resize`: macOS 27 supports resizing the iPhone Mirroring window for compatible iOS 27 devices/apps. Some apps adapt their layouts; others scale. App sizes can be remembered per app. View presets can restore iPhone size or choose actual/zoomed sizes.

[Full feature matrix, exact image references and 66 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-window-presets`: The View menu offers iPhone Size, Actual Size, Zoom In and Zoom Out; keyboard shortcuts include Command-plus, Command-minus and Command-0 for size presets, with Command-9 returning to iPhone Size. Apps can reopen at their last resized size.
- `g27-22.iphone-mirroring-app-adaptivity`: iOS 27 apps running in resizable iPhone Mirroring environments must adapt to changing scene bounds. Do not hard-code portrait orientation, device idiom or UIScreen.main as the scene's active display; use scene/window geometry, size classes and current traits.
- `g27-22.ios27-mirroring-release-regressions`: Apple's iOS 27 release notes record resolved Mirroring issues involving resize after Home, app restart/freeze and iPhone Mini resizing. Treat these as point-release QA history, not current 27.2.1 defects unless reproduced on that exact build.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
