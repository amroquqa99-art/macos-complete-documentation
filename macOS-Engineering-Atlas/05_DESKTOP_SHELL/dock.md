# `shell.dock` — Dock

النطاق | Scope: macOS 27 family documentation; target build `26B131`; no run on that build.

| # | Field | العربية / English |
|---:|---|---|
| 1 | ID | `shell.dock` |
| 2 | Name | Dock؛ الإعدادات في `Desktop & Dock` / Dock; configured in Desktop & Dock. |
| 3 | Purpose | فتح التطبيقات والوصول إلى العناصر والنوافذ المصغّرة. / Open apps and access items and minimized windows. See `apple.dock.guide`. |
| 4 | Location | يسار الشاشة أو أسفلها أو يمينها وفق الإعداد. / Left, bottom or right edge, configurable (`dock.geometry-controls`). |
| 5 | History | لا مقارنة بين الإصدارات في هذا السجل. / Historical comparison pending; historical screenshots cannot establish current geometry. |
| 6 | Appearance | يمكن إظهار نقطة أسفل أيقونة التطبيق المفتوح؛ الشارة منفصلة عن حالة تشغيله. / A configurable dot marks open apps; a badge is distinct from running state (`dock.presentation`, `dock.public-api`). |
| 7 | Geometry | الحجم والتكبير قابلان للضبط؛ الحدود والفجوات والهندسة أثناء التحويم `UNKNOWN`. / Size and magnification are adjustable; limits, gaps and hover geometry remain `UNKNOWN` ([tokens](../23_DESIGN_TOKENS/dock.json)). |
| 8 | Colors and material | لا قيم مثبتة لمعاملات الخلفية أو الانكسار أو اختلافها بالمظهر. / No verified backdrop or refraction coefficients, including appearance variants. |
| 9 | Layers | يفصل وصف القياس بين الخلفية والحاوية والأيقونة والمؤشر والشارة؛ ترتيب التركيب الداخلي `UNKNOWN`. / Annotate backdrop, container, icon, indicator and badge separately; internal composition order is `UNKNOWN`. |
| 10 | States | نموذج الرؤية: `pinned-visible`, `auto-hidden`, `auto-visible`. حالة تشغيل التطبيق والنافذة مستقلة في النموذج. / Visibility model is separate from app and window state. |
| 11 | Triggers | وصول المؤشر للحافة المكوّنة، تغيير الإعداد، فتح تطبيق أو تصغير نافذة. / Configured edge arrival, setting change, app open or window minimize (`dock.visibility`, `dock.presentation`). |
| 12 | Transitions | جدول [حالات الرؤية](../24_STATE_MACHINES/dock.json) يصف وضع الاستقرار لشاشة واحدة؛ ترتيب الأحداث الوسيطة `UNKNOWN`. / The state table models settled single-display outcomes; intermediate ordering is `UNKNOWN`. |
| 13 | Input | مؤشر فوق الأيقونة للتكبير عند التفعيل؛ يلزم اختبار منفصل للوحة المفاتيح والسحب وتغيير هدف النقر أثناء التكبير. / Hover magnifies when enabled; keyboard, drag and moving hit-target behavior require separate tests. |
| 14 | Output | تأثير التصغير وموضعه قابلان للضبط؛ لا تتحول النقطة إلى دليل على وجود نافذة. / Minimize effect and destination are configurable; the running indicator does not count windows (`dock.presentation`). |
| 15 | Motion | فتح التطبيقات قد يُظهر ارتداداً عند تفعيل الخيار. / Launch bounce is configurable. See the [motion timeline](../08_MOTION_AND_ANIMATION/dock.md) for missing endpoints and timing (`dock.presentation`). |
| 16 | Sound | الصوت المقترن بكل إجراء `UNKNOWN`. / Event-specific audio is `UNKNOWN`. |
| 17 | Dependencies | ظروف الاختبار: إعدادات Dock، الشاشة، المساحات، حالة التطبيق والنافذة، وخيارات الوصول. / Test dependencies: Dock settings, display, Spaces, app/window state and accessibility settings. |
| 18 | Relations | `shell.spaces` يؤثر في توفر Dock على الشاشات؛ `window.minimize` يغيّر الوجهة وفق الإعداد؛ `app.system-settings` يضم عناصر التحكم. / Spaces affects display availability; minimize follows the configured destination; System Settings hosts the controls. |
| 19 | Public API | `NSDockTile`, `badgeLabel`, `contentView` لتخصيص البلاطات. / AppKit exposes tile customization (`dock.public-api`); this is no API contract for shell reveal or compositor behavior. |
| 20 | Edge cases | أولوية الحافة عند سحب عنصر أو فتح قائمة، وفقدان الشاشة أثناء إظهار Dock، وFull Screen: `UNKNOWN`. / Edge precedence during drag or menu use, display loss mid-reveal and fullscreen behavior: `UNKNOWN`. |
| 21 | Preferences | الحجم، التكبير، الموضع، الإخفاء، التصغير، الارتداد، مؤشر التشغيل، والاقتراحات/العناصر الأخيرة. / Size, magnification, position, auto-hide, minimize, bounce, indicator and suggestions/recents. Clean-install values unobserved. |
| 22 | Accessibility | قارن Reduce Motion وReduce Transparency وVoiceOver منفردة ثم مجتمعة. / Capture each toggle separately, then in combination. Apple documents settings; Dock-specific deltas and VoiceOver traversal remain unverified (`dock.ax-settings`). |
| 23 | Variants | مع `Displays have separate Spaces` يتاح Dock على كل الشاشات؛ وإلا فهو على الرئيسية. / Separate Spaces makes the Dock available on all displays; otherwise it appears on the main display. This does not establish simultaneous visibility (`dock.display-availability`). |
| 24 | Implementation | افصل مصدر حالة التطبيق عن العرض، ومزوّد حواف الشاشات عن مخطط الحالات. / Separate app-state ownership, edge delivery and visual rendering; see [Linux translation](../19_LINUX_IMPLEMENTATION/dock.md). |
| 25 | Algorithms | لا خوارزمية Apple معلومة؛ توجد دالة تكبير مستقلة في طبقة Linux. / Apple's kernel is unknown; a clean-room candidate is in the Linux layer. |
| 26 | Evidence | [سجل الادعاءات / Claim registry](../SOURCES.json). لا تسجيل زمني من `26B131`؛ [صور المستودع](../../docs/assets/SOURCES.md) لا تمنح قياساً سلوكياً. / No `26B131` time series; vendored visuals do not supply behavioral measurements. |
| 27 | Verification | [مسارات آلية](../25_TEST_SCENARIOS/dock.json) و[إجراءات قياس](../22_MEASUREMENTS/dock.md). / Executable traces and capture procedure; traces validate consistency of the model only. |
| 28 | Acceptance | لكل إعداد قابل للرصد، قارِن البداية والنهاية والوجهة في نفس التهيئة، وسجّل زمن الحدث والأثر قبل تحديد سماحية رقمية. / For each observable control, compare endpoints and destination on the same fixture; record input/output timing before setting any numeric tolerance. |
| 29 | Sources | `apple.dock.settings`, `apple.dock.guide`, `apple.motion.guide`, `apple.display.ax`, `apple.docktile`. |
| 30 | Confidence | `VERIFIED_OFFICIAL` لخيارات Apple الموثقة؛ `INFERRED` لنموذج الحالات. / Official for documented controls; inferred for the visibility abstraction. |
| 31 | Unknowns | علاقة موضع المؤشر بأحجام الجيران، عكس الاتجاه، حدود الالتقاط وسلوك RTL. / Neighbor response, reversal, hit thresholds and RTL behavior remain unknown. |
| 32 | Limitations | لا وصول هنا إلى تشغيل الإصدار أو التقاط الإطارات، ولا ربط للواجهة بشيفرة داخلية. / No runtime capture or attribution to private implementation. |

## G27-02 — Current shell behavior (partial)

- `g27-02.background-notice`: macOS 27 announces the first instance of an app continuing background execution after Quit and identifies that state on Dock hover.
- `g27-02.background-actions`: The Dock can reopen such an app or request that its background execution stop via a contextual action.
- `g27-02.pin-drag`: Dragging an app onto the Dock adds it; dragging an item away until the removal cue is visible removes the shortcut.

Candidate Linux contract: Keep pinned shortcut, open windows, foreground process, background work, notification-once and badge as orthogonal states. Never infer background work from PID existence alone. Stop requires confirmed service identity and authorization; no arbitrary process killing. Reordering must preserve launch identity.

[Cross-component fixtures and handoff](../G27_02_SHELL_CONTRACTS.md). Reference geometry and timing remain unmeasured.

## G27-18 — Visual reference and measurement

- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.fullscreen-presentation`: NSApplication.PresentationOptions are app presentation controls for full-screen/kiosk contexts, not a general user Dock setting. hideDock/autoHideDock and hideMenuBar/autoHideMenuBar are mutually exclusive; hideMenuBar requires hideDock, and autoHideMenuBar requires hideDock or autoHideDock.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-preferences`: Dock size, magnification, edge position (left/bottom/right), minimize effect, titlebar double-click action, minimize-to-app-icon, auto-hide, launch bounce, running indicators and suggested/recent apps are independent user preferences.
- `g27-21.dock-tile-contract`: App tile defaults to applicationIconImage; app tile can show a short string badge but never a smaller app-icon badge. Window tile defaults to miniaturized window content with app badge. Custom contentView draws the entire tile and requires explicit display() updates.
- `g27-21.dock-menu`: Secondary-clicking an app icon opens system and custom Dock menu items. System items vary with app open state; custom actions should also be available in menu bar or app UI. applicationDockMenu supplies the app menu.
- `g27-21.dock-running-recents`: Running-app indicators and suggested/recent apps are independent Dock settings; do not conflate a running indicator with an unread badge or recent-item tile.
- `g27-21.system-ui-integration-boundary`: Public APIs customize app integrations (Dock tile/menu, Control widgets, notification content/actions, Spotlight indexing), not the complete system Dock/Control Center/Notification Center/Spotlight UI. Exact shell geometry requires native reference captures.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.handoff-entry-points`: When a supported activity is available nearby, the Handoff affordance appears at the Dock's right end (or bottom when Dock is vertical); Command-Tab can switch to the app carrying the activity. On iPhone it appears in the App Switcher; on iPad at the Dock's right end.

[Full feature matrix, image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).

## G27-24 — Security and privacy evidence

- `g27-24.background-apps-after-quit`: macOS 27 can keep an app running after its window/app is quit to complete work; a notification and Dock indication can disclose this, and the background app may retain access to sensors or personal data previously granted. **Sources:** [g27-24.background-activity-27](https://support.apple.com/en-us/125671) · [g27-24.login-items-27](https://support.apple.com/en-il/guide/mac-help/mh15189/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
