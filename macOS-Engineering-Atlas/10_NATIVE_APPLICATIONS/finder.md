# `app.finder` — Finder

النطاق: التصفّح والمعاينة وSmart Folders وفق دليل macOS 27. / Scope: browsing, previews and Smart Folders as documented for macOS 27.

| Fields | العربية / English |
|---|---|
| 1–4: identity, purpose, location | `app.finder`؛ Finder؛ إدارة المواقع والملفات من تطبيق يُفتح من Dock. / Finder manages file locations and opens from the Dock. |
| 5: history | لا مقارنة إصدار في هذا السجل. / Historical deltas pending. |
| 6–9: visual, geometry, material, layering | شريط جانبي ومبدّل عرض في شريط الأدوات ومنطقة محتوى. Gallery يعرض معاينة وشريط عناصر أسفلها. الأبعاد والمواد والتركيب `UNKNOWN`. / Sidebar, toolbar view switch and content area; Gallery shows a preview above a filmstrip. Geometry, material and compositing are unknown. |
| 10–12: states, triggers, transitions | `Icon`, `List`, `Column`, `Gallery` تعرض الموقع نفسه بأساليب مختلفة. النقر على وجهة جانبية يغيّر الموقع؛ زر العرض يغيّر تمثيله. أثر تبديل العرض على التحديد والتركيز والتمرير ينتظر الرصد. / Sidebar selection navigates; view control changes presentation. Selection, focus and scroll preservation remain unverified. |
| 13–14: input, output | `Shift-Command-N` ينشئ مجلداً؛ `View > Show Preview` يعاين الملف المحدّد دون فتحه. `File > New Smart Folder` ثم `+` لضبط المطابقة؛ لا تُنقل الملفات (`finder.views`, `finder.smart-folders`). / New Folder shortcut, preview without open, and query-based Smart Folder creation without moving files. |
| 15–16: motion, sound | انتقال الأعمدة وGallery وأصوات العمليات `UNKNOWN` لهذا البناء. / Column/Gallery transition timings and operation sounds unknown. |
| 17–18: dependencies, relations | `fs.file-previews`, `fs.tags`, `shell.spotlight`, `fs.icloud-drive`, `shell.dock`. مرشّح Smart Folder يعرض النتائج؛ لا يُفترض استخدام آلية فهرسة بعينها من دليل المستخدم. / Smart Folders show matches; the guide alone does not establish an indexing implementation. |
| 19: public APIs | لا استنتاج لواجهات Finder الداخلية. / No private Finder API inferred. |
| 20: edge cases | اختبر ملف معاينة غير مدعوم، إزالة وسيط خارجي أثناء عرضه، وملف يحمل وسمين؛ سلوك الأخطاء غير مرصود. / Test unsupported preview, unplugged volume and a doubly tagged file; errors unobserved. |
| 21–23: preferences, accessibility, variants | `Finder > Settings > Sidebar` يضبط الشريط؛ تحقّق من ترتيب VoiceOver وRTL لكل نمط. قارن التخزين المحلي بـ iCloud Drive دون افتراض عمله خارج الاتصال. / Sidebar preferences are documented; VoiceOver, RTL, and offline cloud behavior need fixtures. |
| 24–25: implementation | افصل موفّر المواقع وواجهة العرض ومحرّك الاستعلام. احفظ قواعد Smart Folder كمواصفة استعلام وافصلها عن عمليات نقل الملفات؛ هذا تصميم مرشح. / Separate location, view and query state. Store Smart Folder criteria separately from file mutation; candidate design. |
| 26–29: evidence, tests, acceptance, sources | `apple.finder.guide`. اختبر عرض مجلد ثابت عبر الأنماط الأربعة، معاينة ملف دون فتح تطبيق، وإضافة ثم إزالة وسم مع مطابقة Smart Folder. تحقّق من ثبات موقع الملف ومحتواه. / Check four views, preview without launch, then add/remove a matching tag; assert original file path and content persist. |
| 30–32: confidence, unknowns, limits | `VERIFIED_OFFICIAL` لمسارات الدليل؛ قياسات وبنية داخلية وجرد كامل للشاشات والاختصارات غير متاحة لهذه الدورة. / Official for cited behavior; measurements, internals and exhaustive screens/shortcuts are pending. |

## L08a — Detailed interaction contracts / عقود التفاعل

| State / الحالة | Trigger and observable outcome / المحفز والنتيجة |
|---|---|
| Folder presentation | Store sorting and arrangement per location; reopening the folder retains them. `finder.l08-sort-persist` |
| List header | Select attribute via header; repeat reverses direction. Initial direction for a new attribute is not established. `finder.l08-sort-reverse` |
| Folder priority | Name sorting has an optional folders-first preference. Other sort keys and descending interaction need observation. `finder.l08-folders-first` |
| Column geometry | Drag divider to resize; double-click to fit names. List column visibility is independently configurable. Exact width limits unknown. `finder.l08-columns` |
| Saved query | Save criteria, name and destination; sidebar pin is optional. Reopen criteria through Action menu. `finder.l08-smart-save`, `finder.l08-smart-edit` |
| Query refresh | File creation, modification and deletion affect membership automatically; latency and indexing exclusions remain unknown. `finder.l08-smart-live` |
| Rename | Return begins and commits single-item editing. Multi-item dialog supports replace, add before/after and formatted numbering/date. Collision handling, extension preservation and undo require reference tests. `finder.l08-rename-single`, `finder.l08-rename-modes` |
| Conditional AI | Filename suggestions have a Finder preference; do not assume model access, supported language or availability. `finder.l08-suggest-names` |

Historical anchors: Panther consolidated navigation destinations; Mavericks added tabs and tags (`lineage.finder-favorites`, `lineage.finder-tabs-tags`). These are release-scoped announcements, not claims about unchanged behavior.

Independent Linux proposal: separate persistent per-location presentation from query membership and filesystem mutations. Treat rename as a previewable operation; refuse collisions in the candidate planner rather than silently overwrite. This is a safety choice, not observed Finder collision behavior.

[Reference fixtures and research log](../25_TEST_SCENARIOS/finder-l08.md). [Candidate model](../26_INTERACTIVE_EXAMPLES/finder_policy.py).

## L08b — Transfer and collision contracts

- `finder.l08b-copy`: distinguish cross-volume default copy, explicit Command move and Option copy. Modifier conflicts beyond the documented combinations remain unknown.
- `finder.l08b-alias`: Option-Command drag creates an alias; do not equate its persistence or resolution with a Linux symbolic link.
- `finder.l08b-merge`: for the documented same-name folder Option-drag workflow, additional items permit a merge choice; differing versions of identically named files restrict the dialog to stop/replace. The guide does not establish version comparison, recursive collision handling, atomicity or undo semantics.
- `finder.l08b-new-folder`: disabled New Folder is a capability signal, not proof of a specific permission error.
- `finder.l08b-group`: selection context action creates a containing folder. Partial failure and rollback are unverified.

Independent implementation: plan intent before mutation, require explicit approval for replacement, and revalidate destination identity before committing. Never infer file equality from names alone. See [transfer fixtures](../25_TEST_SCENARIOS/finder-l08.md#l08b--transfer-fixtures-not-run).

## L08c — Cloud availability and failure states

Separate local availability, synchronization, retention preference and error state. The guide does not specify internal File Provider transitions or retry timing.

- `finder.l08c-download`: Downloading a cloud-only item enables offline use; Remove Download removes the local download.
- `finder.l08c-pin`: Keep Downloaded retains local availability despite storage optimization; toggling it off removes the preference.
- `finder.l08c-move-out`: Moving an item from iCloud Drive into a local folder removes it from the synchronized cloud location across configured devices.
- `finder.l08c-status-column`: List view can expose a dedicated iCloud Status column; most transfer indicators also appear beside item names.
- `finder.l08c-status-errors`: Ineligible and Out of Space are distinct statuses; Waiting to Upload means the item is not yet stored remotely.
- `finder.l08c-status-progress`: Transfer progress is represented by a pie indicator; sidebar progress can aggregate transfers.
- `finder.l08c-status-ready`: Downloaded indicates synchronized local availability; cloud-only items require connectivity or a download.

Independent Linux proposal: never infer successful remote upload from local availability; distinguish local eviction from synchronized removal. Require explicit confirmation for a move out of a synchronized namespace. Preserve pending local changes when offline or quota-blocked; actual provider conflict resolution remains unspecified. Expose status text to assistive technology rather than relying on icon color. See [cloud fixtures](../25_TEST_SCENARIOS/finder-l08.md#l08c--cloud-fixtures-not-run).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.path-navigation`: Path bar folder controls expose subfolders and a contextual pathname-copy command.
- `g27-08.sidebar-bookmarks`: Folder or disk favorites can be dragged in; files and applications use Command-drag. Removing a favorite removes the reference, not the original object.
- `g27-08.sidebar-layout`: Sidebar width, order, visibility and section expansion can be changed independently; the Show Sidebar command may require enabling the toolbar first.
- `g27-08.toolbar-coupling`: Hiding the toolbar hides the sidebar as well and relocates the status bar to the window top.

Independent Linux candidate: Keep location, per-location view settings, toolbar/sidebar visibility, section collapse and favorites distinct. Adding or removing shortcuts does not mutate the target file. A path-bar command operates on its own ancestor, not the selection. Capture precise geometry, transition timing and focus on Mac.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.

## G27-17 — Control microstates (partial)

- `g27-17.save-panel`: Save panels can constrain content types and prompt about other extensions when configured to allow them. Independent Linux candidate: Validate filename, type and actual backend permission separately; never treat a dialog response as successful write.
- `g27-17.outline`: Outline views expose expansion state and may notify selection changes during mouse tracking. Independent Linux candidate: Keep stable item IDs, expansion, focus and selection distinct; cancel stale selection after removal.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.web-scanner-limit`: Visual Regression Scanner captures Playwright-rendered web pages from sitemaps and performs pixel diffs; it is not a native macOS or GNOME desktop screenshot harness.
- `g27-18.editorial-comparisons`: Independent reviews provide useful qualitative evidence for Liquid Glass, window corners, title bars, sidebars, toolbars and icons. Their compressed/composite images have unknown calibration and exact point-build capture conditions.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-19 — Window chrome, toolbars and sidebars

- `g27-19.liquid-glass-diffusion`: Apple tuned Liquid Glass to diffuse complex content more effectively, darkened its edge, brightened specular highlights and added a user slider from ultra-clear to fully tinted; accessibility settings adapt the result.
- `g27-19.sidebar-edge-accent`: macOS 27 sidebars expand to window edges while refracting app content and wallpaper; sidebar icons regain the app accent color to clarify the key window, with per-item tint support in List and Label APIs.
- `g27-19.toolbar-scroll-edge`: A uniform toolbar effect appears automatically when content scrolls beneath floating bars. Automatic, hard and soft styles exist; automatic is preferred, one effect per view, only when scroll content is behind floating interface.
- `g27-19.toolbar-layout-groups`: Toolbar controls occupy leading, center and trailing groups. Keep groups logical and limited; leading navigation and trailing critical actions remain available, center items may customize and collapse; aim for at most three groups.
- `g27-19.toolbar-overflow`: macOS automatically moves toolbar items that no longer fit into system overflow. Do not add a manual overflow menu; preserve essential leading/trailing items and test resize thresholds and customization.
- `g27-19.toolbar-style-enum`: ToolbarStyle defaults to automatic and includes unified, expanded, preference and unifiedCompact. These are distinct placement/spacing modes; no exact heights or margins are inferred from enum semantics.
- `g27-19.sidebar-sizing-behavior`: macOS sidebars have small, medium and large sizes affecting row height, text and glyph size; users can change sidebar icon size in General settings. Sidebars may collapse as windows shrink; do not place critical actions at the bottom.
- `g27-19.sidebar-background-extension`: Sidebars can float in the Liquid Glass layer while visually rich content extends underneath. NSBackgroundExtensionView can extend content beyond safe areas under titlebar/sidebar/inspector and modifies edge content to fill the container.
- `g27-19.toolbar-item-groups`: NSToolbarItemGroup subitems are attached and dragged as a single item; the system adapts presentation to available space/settings, and a subitem action takes precedence over the group action.

[Window chrome contracts](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json) · [Detailed design and state map](../G27_19_WINDOW_GLASS_CHROME.md). Numeric radii, heights and thresholds remain unmeasured.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.app-menu-structure`: The active app name is bold. The app menu begins with About, followed by a separator, Settings and app-level commands, then Services, Hide, Hide Others, Show All and Quit in the documented order.
- `g27-20.file-view-window-menus`: File manages documents and Close; View customizes window appearance; Window navigates/manages windows. Provide a Window menu even for a single-window app and include Minimize and Zoom for Full Keyboard Access.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.dock-menu`: Secondary-clicking an app icon opens system and custom Dock menu items. System items vary with app open state; custom actions should also be available in menu bar or app UI. applicationDockMenu supplies the app menu.
- `g27-21.spotlight-browse-modes`: Spotlight exposes Applications, Files, Actions and Clipboard browse modes. Command-1..4 select them; Tab searches within an app; slash filters; Space opens Quick Look; Command reveals path; Return opens.
- `g27-21.spotlight-private-index`: Core Spotlight stores app-specific search indexes on device. Use named indexes; create a protected index for sensitive data and delete indexed items when their source content is removed.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.airdrop-accept-destination`: Devices signed in to the same Apple Account automatically accept and save transfers. Other transfers require explicit acceptance. The destination depends on item type and receiving app; if AirDrop is open in Finder, the accept/decline prompt appears in Finder rather than Notification Center.
- `g27-22.icloud-drive-sync-state`: iCloud Drive requires the same Apple Account and Sync this Mac. Finder exposes sync status. Turning iCloud Drive off on one device means that device's documents/data are not kept current; an item appearing in Finder does not prove its full bytes are local.
- `g27-22.icloud-sharing-permissions`: Shared files/folders distinguish Only Invited People from Anyone with the Link, Can View Only from Can Make Changes, and whether participants may add others. Stop sharing revokes access to the shared source, but a participant's independent copy may remain accessible.

[Full feature matrix, image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.iphone-mirroring-drag-drop`: Supported apps can transfer files, photos and videos between Mac and iPhone by dragging into or out of the Mirroring window. This is an app-supported transfer path, not a guarantee that every app exposes arbitrary filesystem access.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).

## G27-23 — Finder filename intelligence and column sizing

- `g27-23.finder-ai-file-names`: Finder Settings > General > Suggest File Names enables Apple Intelligence filename suggestions in supported creation, rename, save and editing flows. Keep manual naming as the fallback; do not assume all file types or language/region/device combinations are eligible.
- `g27-23.finder-column-sizing`: MacRumors reports column autosize/reset commands from a column's bottom context menu. This is release-era reviewer evidence, not an Apple API guarantee. Capture actual width, focus and keyboard behavior on 26B131.
- `g27-23.apple-intelligence-eligibility`: feature-specific hardware, language, region and possible daily usage gates apply; do not expose a single global AI-enabled state.
- `g27-23.review-app-ui-observations`: independent review screenshots help locate changed sidebar and toolbar states, but are not geometry measurements.

[Full G27-23 native-app workflows and exact image references](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts and fixtures](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).
