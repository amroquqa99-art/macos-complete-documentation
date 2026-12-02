# حالة التنفيذ / Checkpoint — 2026-12-01

- ثُبّت بناء Golden Gate وفُصل الـ beta، وفُهرست 390 وحدة مرشحة في 16 نطاقاً. / Baseline and beta recorded separately; 390 candidate components cataloged across 16 sections.
- 390 من 390 مدخلًا مفهرسًا لها سجل أولي، بعد إضافة تسعة سجلات تاريخية. هذا عدّ للسجلات الأولية؛ اكتمال المواصفات والقياس يتبع مصفوفة القبول. / All 390 catalogued entries have an initial record after nine historical additions. Specification depth and measurements are tracked separately in the acceptance matrix.
- لا تتوفر جلسة macOS لرصد `26B131`. / This environment cannot capture `26B131`.
- نموذج `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` ظهر في فهرس المزوّد. لم يظهر مسار `delegate_task` في الجلسة، فلم يُشغّل النموذج ولم تُختبر قدراته. أسفرت محاولات التوكيل السابقة عن HTTP 429؛ لم تُنجز مراجعة مستقلة ولا عمل D_AI منفّذ. / The model was listed, but no delegation route was exposed and no capability run occurred. Earlier delegate attempts were rate-limited; no independent or D_AI review was completed.
- جميع المداخل الـ390 لها سجل أولي، وكل سجل يربط حقل الأدلة بسجل SOURCES.json؛ جرى فرض ذلك آليًا. / All catalogued entries have an initial record, each tied to the evidence registry by contract.
- سجل العلاقات مستمد آليًا من نص السجلات؛ اختبار العقد يعيد اشتقاقه ويقارنه بـ`relations.csv`. العدد يقرأ من الملف لا من هذا النص. / The relations log is derived from record text; a contract test re-derives and compares it. The count is read from the file, not from this prose.
- لم تُنفّذ أي حاسة (fixture) على `26B131`؛ سجّلت كلها كبروتوكول وبروابطها. / No fixture ran on `26B131`; each is recorded as a protocol with links.
- أولوية الاستكمال: تعميق مواصفات المكوّنات وقياس السيناريوهات عند توفر العتاد. / Priorities: deepen specifications and measure fixtures when reference hardware is available. See [tasks](TASKS.md).

## Historical research batch L01 — 2026-11-30

- 25 release-scoped events, 14 new sources and 27 new evidence claims; [lineage](20_HISTORICAL_EVOLUTION/feature-lineage-01.md). This is supplemental research, not an increase to the 378 catalogued components. Current evidence is explicitly scoped; no reference runtime tests or independent review performed. Added automated registry and lineage contract tests; execution result must be checked in CI.

## L02 — classic Macintosh archaeology (partial)

24 scoped events, 10 sources, 27 claims. See [L02](20_HISTORICAL_EVOLUTION/feature-lineage-02.md) for evidence restrictions and remaining tasks. No runtime measurement. L01 merged after CI success. L02 CI and independent review pending; continue missing classical releases and L03 without claiming era completeness.

## L03 — NeXTSTEP to Aqua (partial)

L02 merged into main at `aaa4f108233e03a4bd7e738534003bf2a4d654df`. Added 20 scoped events, eight sources and 20 claims in [L03](20_HISTORICAL_EVOLUTION/feature-lineage-03.md), with comparison/contrast semantics and fixture proposals. No runtime or independent review. CI must be confirmed; continue L04 and the listed transition research gaps.

## L04 — Less-visible behaviors and legacy features (partial)

L03 merged; its CI run 46411048549 succeeded. Added 22 scoped feature events, 22 claims and 3 new sources in [L04](20_HISTORICAL_EVOLUTION/feature-lineage-04.md), with explicit preconditions and unexecuted fixtures. Five candidate pages returned HTTP 429 and were not used for new verified claims. No runtime measurement or independent review. Continue L05 and the L04 research queue after confirming CI.

## L05 — release-specific deltas (partial batch 1)

L04 merged after CI success (run 46411804831). Added 26 scoped events, 10 sources and 26 claims in [L05](20_HISTORICAL_EVOLUTION/feature-lineage-05.md), including point-release gates, deferred/beta capability and regression candidates. No runtime or independent review. Remaining release families and point releases are listed in L05; CI must pass before merging. Continue L05 and subsequent paths without claiming completeness.

## L06 — window resize behavior (partial)

L05 merged after CI success (46413230817). Deepened window.resize with eight public AppKit sources and eight claims, updated derived relations, added an independent policy model, six model/evidence tests and eight unexecuted reference fixtures. Reviewed Apple documentation Markdown; two regional tiling pages were rate-limited and not used. No runtime/independent review; further focus, placement, window switching, accessibility and geometry remain open. Continue L06 and L07 after CI.

## L07 — motion interruption and preference policy (partial)

L06 merged after CI success (run 46418288234). Added six Apple sources and eight scoped claims; deepened interruption and reduced-motion records, updated derived relations, added an independent linear transition model with eight tests and seven proposed reference fixtures. Read three archived Core Animation pages and two API search results with full discussion; Reduce Motion notification evidence is from indexed Apple text (direct page yielded only shell content). No macOS runtime, calibrated timings or independent review. CI passed; merged to main. Continue L07 visual materials, geometry and motion evidence; L08 can proceed without declaring L07 complete.

## L07b — Liquid Glass material contracts (partial)

L07 merged after CI success (46419209845). Reviewed WWDC25 session 219 transcript, SwiftUI custom-glass and AppKit standard-material Markdown, and HIG Materials. Added 3 sources, reused the existing HIG source, and registered 13 scoped claims across six records. Added seven unexecuted visual fixtures, a candidate Linux material policy and executable tests. Reference tokens remain unknown; no actual Mac capture, shader or independent reviewer. Continue L07 geometry/material calibration and L08 app behavior without claiming completeness. CI pending.

## L08a — Finder interaction contracts (partial)

L07b merged into main at 5f776ed6abc5f1ffc728944d067624a897c4ce97. L01 CI 46406746974 rechecked successful. Added 3 Apple guide sources and 10 claims, two historical links, a candidate policy and tests, and reference fixtures. Sources read via indexed full guide sections; two rolling guides not pinned to a build. No runtime or independent review. CI pending. Continue Finder collision, accessibility, keyboard and cloud failure cases, then Preview and other apps; earlier historical gaps remain open.

## L08b — Finder transfer and collision (partial)

PR9 merged at 9f2a7aed248fb29057207c5a52fe5aaf60081cd3. L01 CI rechecked successful. Added one rolling Apple guide source, five scoped claims, six unexecuted fixtures and a candidate transfer policy test. Regional copies agree but independent evidence and runtime remain pending. Next: undo, accessibility, cloud errors and Preview. CI pending.

## L08c — Finder cloud states (partial)

PR10 merged after CI 46460415003 at c03ae20cae5507ee7f427ef6efa0ee78e750b885. L01 CI rechecked successful. Added two Apple guide sources, seven scoped claims, seven unexecuted fixtures and independent policy tests. No runtime, independent review or measured retry timing. CI pending. Next: Preview, then remaining Finder undo and accessibility gaps.

## L08d — Preview PDF contracts (partial)

PR11 merged at 22984c1e4ba20baf3b2512dac0c783b24105599c after successful CI 46470098894. Added six sources, nine scoped claims, candidate disclosure-policy tests and proposed reference fixtures. Direct annotation guide verified; signature evidence indexed, crop direct page rate-limited. qpdf 11.5 supports the independent permission caveat only. No macOS runtime or independent reviewer. CI must be checked before merging. Next: signature lifecycle, accessibility and page operations, then remaining native apps.

## L08e — Preview pages and signature lifecycle (partial)

PR12 merged at 365ab4253805f28a77661469874447f4651b9a74 after CI 46484219554 succeeded. Added five sources and twelve scoped claims, proposed reference scenarios and candidate page-transaction tests. No runtime or independent reviewer. CI pending. Next: Preview image tools and shortcuts, then other native apps; retain earlier gaps.

## L08f — Preview image tools (partial)

PR13 already merged at 578392a377946013829e0c4f8bda6415d6c68423; CI 46484956467 verified successful. Added eight sources and fourteen scoped claims, candidate geometry/export policy tests and unexecuted image fixtures. Evidence from indexed guides, including explicit 26 and 27 scopes; Pillow is independent backend evidence only. No runtime or independent reviewer. CI pending. Next: TextEdit and other native apps; retain Preview HDR, metadata, accessibility and error gaps.

## L08g — TextEdit formats and encoding (partial)

PR14 merged at e0f68630c995501c9e2ca4da2f815828ec9128ff after successful CI 46486516304. Added eight scoped sources, fifteen claims, independent format/codec policy tests and unexecuted reference fixtures. Three Apple direct fetches returned 429; limited indexed excerpts explicitly scoped. No reference runtime, independent reviewer or full Linux editor. CI pending. Next: TextEdit typography, tables, attachments, RTL, accessibility and autosave conflicts, then other apps. Earlier gaps remain open.

## L08h — TextEdit layout and attachments (partial)

PR15 merged at f6fa545b97d0e8e61ec19e4b1ef97faa3a9c2009 after CI 46487054823 succeeded. Added eight sources and thirteen scoped claims; direct Apple requests rate-limited, indexed evidence scoped. Added candidate layout policy tests and unexecuted reference fixtures. No runtime or independent review. CI pending. Next: other native apps, retain TextEdit accessibility, autosave, attachment extraction and table-operation gaps.

## L08i — Notes organization and protection (partial)

PR16 merged at 3361e0e1aca71874f20a429e86a31c54c07b17d3 after CI 46487793833 succeeded. Added nine sources and sixteen scoped claims, proposed reference scenarios and candidate policy tests. Password guide directly read; two direct requests returned 429; indexed evidence and first-party cross-checks scoped. No Mac runtime or independent reviewer. CI pending. Next: Notes editing, attachments, checklists and Quick Note; then other apps. Earlier gaps remain open.

## L08j — Notes editor and portability (partial)

PR17 merged at ca5a14a883797560fc2c57b7e6aa4de295cc6b43 after CI 46488216056 succeeded. Added ten sources and eighteen claims, candidate checklist/privacy tests and unexecuted fixtures. Direct lists/search plus indexed Quick Note/audio; three direct opens rate-limited. Independent Tahoe review cross-checks Markdown, beta asset observation remains scoped. No runtime or independent reviewer. CI pending. Next: other native apps (Reminders), retain Notes internal links, accessibility, attachment fidelity, math and sync gaps.

## L08k — Reminders scheduling and hierarchy (partial)

Stacked on PR18 head 8beafe6f966c5ba757a7241d7fdd526cfa309a2c while its CI 46489260660 was still running; do not merge this batch until parent merges and this PR is retargeted to main and CI rechecked. Added nine sources and seventeen scoped claims, candidate policy tests and unexecuted reference fixtures. Direct date and smart-list guides plus indexed sections; direct Calendar guide returned 429. Independent Sequoia review corroborates Calendar integration. No runtime or independent reviewer. Next: Reminders templates, grocery lists, notifications and accessibility; preserve gaps.

## L08l — Reminders list views and template privacy (partial)

PR19 merged at 8cabd58ee60bc5aac21f74e5b6aad21ed41ac0e4 after successful CI 46489735730. Added six sources, thirteen scoped claims, candidate view/snapshot tests and proposed reference fixtures. Two Apple direct guides read and five other direct opens returned 429; indexed evidence scoped. No Mac runtime or independent reviewer. CI pending. Next: Calendar native-app behavior; retain Reminders notification, accessibility, classifier and recovery gaps.

## L08m — Calendar time and recurrence (partial)

PR20 merged at e5e9c867645c9b90dfd29d01800f79ae328dc78b after CI 46491470437 succeeded. Added eight sources, fifteen scoped claims, reference fixtures and candidate interchange-policy tests. Three Apple direct opens returned 429; indexed evidence scoped; RFC 5545 inspected directly, separate from Apple behavior. No reference Mac or independent reviewer. CI pending. Next: Calendar sharing, subscriptions, views, alerts and import/export restore; retain earlier gaps.

## L08n — Calendar sharing and restoration (partial)

PR21 merged at f1074bd767d9af5107f7a605c0615607fef53283 after CI 46492043609 succeeded; L01 CI 46406746974 remains successful. Four indexed official sources, twelve claims, reference fixtures and candidate policy tests. No reference Mac or independent review. Next: Calendar alerts and accessibility, then remaining native apps. CI pending.

## L08o — Calendar alerts and travel (partial)

PR21 merged at f1074bd767d9af5107f7a605c0615607fef53283; PR22 merged at ef0e9142dbd5118d4bd8660e1851f6f1f5ab2e6b after CI 46493098038 succeeded. Added seven scoped sources and twelve claims, candidate alarm-policy tests and unexecuted fixtures. Four direct Apple requests returned 429; indexed evidence scoped. Freedesktop 1.3 documents candidate Linux interface only. No reference Mac or independent reviewer. CI pending. Next: Mail; retain Calendar and earlier gaps.

## L08p — Mail messages, rules and send/privacy (partial)

PR23 merged at 378973bbe5a95f9f6a917dbedf8338e9c80d9c61 after CI 46494029276 succeeded. Added eight sources, thirteen scoped claims, candidate queue/query policy tests and reference fixtures. Two direct guides inspected, three direct requests returned 429; indexed evidence scoped. RFC 5321 is protocol evidence only. No Mac runtime or independent reviewer. CI pending. Next: Mail attachments, conversation state, follow-up, junk and account migration; retain earlier gaps.

## L08q — Mail attachments, threads and migration (partial)

PR24 merged at 56f8f6c4cd323223105907047aa64733447070db after CI 46500330476 succeeded. Added ten sources, eighteen scoped claims, candidate policy tests and unexecuted fixtures. Indexed Apple guides; one direct request returned 429. RFC 5322 is protocol evidence only. No Mac runtime or independent reviewer. CI pending. Next: Safari native app; retain Mail account/provider migration, accessibility, sync and classifier gaps.

## L08r — Safari profiles and private sessions (partial)

PR25 merged at 5a01598f802e24400d01bc5f7b46b2f9dd9e7ca9 after successful CI 46500759408. Added nine sources and seventeen scoped claims, independent session-policy tests and unexecuted reference fixtures. Five direct Apple fetches returned 429; indexed excerpts scoped; WebKitGTK migration guide directly read. No Mac runtime or independent reviewer. CI pending. Next: Safari extensions, web apps, website permissions and tracking protection; retain previous gaps.

## L08s — Safari web apps, extensions and tracking prevention (partial)

PR26 merged at 38ec6f97e5a4714f62e33b41604ba3da81d817fe after CI 46502089668 succeeded. Added six sources and fifteen scoped claims, independent policy tests and unexecuted reference fixtures. Five pages directly inspected, one website-settings fetch returned HTTP 429. First-party evidence only; distinguish historical 2020 storage policy from 27 domain blocking. No Mac runtime or independent reviewer. CI pending. Next: Safari Reader, Reading List, website data and remaining native apps; retain earlier gaps.

## L08t — Safari reading, history and portability (partial)

PR27 merged at d1ae7a8b429abf5d6b14658aea452b8b77c07f08 after CI 46502641588 succeeded. Added ten sources and fifteen scoped claims, candidate policy tests and reference fixtures. Indexed evidence; one direct Apple request returned 429. Mozilla Readability security guidance is candidate-backend evidence only. No Mac runtime or independent reviewer. CI pending. Next: remaining native apps, retain Safari bookmark, accessibility, security and visual gaps.

## L08u — Photos library and asset lifecycle (partial)

PR28 merged at a862292490570af0c7065479f88c56e38e630e36 after CI 46504268799 succeeded. Added nine sources and seventeen scoped claims, independent policy tests and unexecuted reference fixtures. Direct Photos settings read; four other direct opens returned 429; indexed evidence scoped. No Mac runtime or independent reviewer. TASKS.md: 19 checked / 33 total, 14 unchecked; not weighted completion or empirical acceptance. Next: Photos nondestructive editing, Live Photo adjustments, search and shared-library permissions; retain earlier gaps.

## L08v — Photos editing and motion assets (partial)

PR29 merged at 3633e0da3bf7acfe3cad8e1b8cf60d118beebefc after CI 46506972791 succeeded. Added nine sources and fourteen claims, candidate policy tests and unexecuted fixtures. Three direct Apple requests returned 429; indexed guide sections scoped. darktable 5.6 comparison is independent candidate evidence only. No Mac runtime or independent reviewer. Next: Photos search, people, shared library and permissions; retain earlier gaps.

## L08w — Photos shared libraries, albums, search and memories (partial)

PR30 merged at 5dc567cd1f7806a7505b08ab8f6d367889ae83c4 after CI 46507610837 succeeded. Added ten source records (one regional duplicate explicitly identified), eighteen scoped claims, candidate policy tests and unexecuted reference fixtures. Direct Apple support and macOS 27 album guide, independent Ventura review; four direct fetches returned 429. Exactly seven days for forced departure remains unspecified. No Mac runtime or independent reviewer. CI pending. Next: native Contacts and remaining apps; retain Photos rendering, search, accessibility and sync gaps.

## L08x — Contacts identity and interchange (partial)

PR31 merged at fc13f2aa706f93da065bd2077770fddc8602d5d6 after CI 46508662522 succeeded. Added eleven source records and sixteen scoped claims, candidate policy tests and unexecuted reference fixtures. Four direct Apple requests returned 429; indexed sections scoped. RFC 6350 direct text is vCard 4.0 protocol evidence only, not Apple support. No Mac runtime or independent reviewer. CI pending. Next: Contacts My Card, directory, printing and Calendar/Mail integration; retain earlier gaps.

## L08y — Contacts printing (partial)

PR32 merged at 1c49c7ff9cd13f086fbc1095179913d616513f90 after CI 46513204621 succeeded. Added one scoped source and six claims from indexed Apple guide, reference fixtures. No runtime or independent reviewer. Next: My Card, directory lookup, address formats and system integration. CI pending.

## L08z — Contacts system integration (partial)

PR32 merged at 1c49c7ff9cd13f086fbc1095179913d616513f90; PR33 merged at 5c57956be63253e4b9a22deb866cba71f156d43e after successful CI 46513807632. Compared parsed registry before merging PR33: one source and six claims added, zero removed or changed; large textual diff is primarily reformatting. Added eight source records, twelve scoped claims, candidate tests and unexecuted fixtures. Four Apple direct fetches returned 429; indexed evidence scoped; developer Markdown directly inspected. No Mac runtime or independent reviewer. CI pending. Next: Messages native app, retain Contacts Mail/Phone, locale and access-revocation gaps.

## L08aa — Messages lifecycle and transport (partial)

PR34 merged at 25710e566e745e1ab408470b11ecba44fc9dcd79 after CI 46515303029 succeeded. Added six source records and fourteen scoped claims; two direct Apple guides read, three direct fetches returned 429, indexed excerpts scoped; independent Ventura review corroborates historical edit/unsend. Candidate policy tests and unexecuted fixtures. No Mac runtime or independent reviewer. CI pending. Next: Messages groups, reactions, attachments, screening, read receipts and notification controls; retain earlier gaps.

## L08ab — Messages groups and interactions (partial)

PR35 merged at 5c9db6700045e7b23cf7e186a56f3f60feadb862 after CI 46515952522 succeeded. Added nine source records (one repeated URL from L08aa), sixteen scoped claims, candidate tests and unexecuted fixtures. Group guide direct read; three other direct fetches returned 429; indexed evidence scoped. No Mac runtime or independent reviewer. CI pending. Next: Messages backgrounds, attachment gallery, location sharing, collaboration, accessibility, then remaining native apps. Preserve earlier gaps.

## L08ac — Messages backgrounds, location and project surfaces (partial)

PR36 merged at 486a4ecdb3b6b21fb18612585560a5e479e26402 after CI 46516562793 succeeded. Six new source records, sixteen claims, reuse of prior effects source, candidate tests and unexecuted reference fixtures. Three guides directly inspected; three direct requests returned 429; limited indexed evidence scoped. No Mac runtime or independent reviewer. Next: FaceTime and remaining native apps; retain Messages accessibility, visual timing, service and sync gaps.

## L08ad — FaceTime call admission and sharing (partial)

PR37 merged at b6e0d744c8fa4f375d5ff879858d5976378b7d5d after successful CI 46518487185. Rechecked the sixteen added Messages claims using directly inspected background/effects/collaboration pages and indexed location/search/media/shared-content bodies; no independent behavioral measurements. Added seven FaceTime sources and fifteen scoped claims, candidate tests and unexecuted fixtures. Three direct guides inspected; two direct page requests returned HTTP 429. No Mac runtime. Created a per-component L08/L09 work ledger, not a completion certificate. Next: FaceTime device/audio/video and remaining applications; continue automatically, preserving earlier verification gaps.

## L08ae — FaceTime device, audio/video and accessibility (partial)

PR38 merged at a919cab36e499bd178262c0437ff0e4694c80989 after CI 46520827303 succeeded; workflow steps Run unit tests and Run Engineering Atlas contracts succeeded. Added eleven source records and eighteen scoped claims from indexed first-party text, one direct support request returned 429. Updated FaceTime ledger entry. Candidate policy tests and unexecuted fixtures; no Mac runtime or independent reviewer. Next: remaining FaceTime gaps and parallel batches for less-developed native apps; continue L08 then L09 without interim user reports. Earlier source audit and empirical gates remain open. D_AI root 00_START_HERE.md fetch returned 404; no D_AI runtime claimed.

## L08af — Calculator, Clock and Weather (partial)

PR39 merged at e334cdf094833fddeb0f14019dcdc547b0fac88f after CI 46521359644 succeeded. Added 17 source records and 25 scoped claims across three utility apps, with candidate fixtures/tests. Indexed guide bodies read via targeted search; no direct fetch or HTTP failure asserted for these sources. Weather overview and stopwatch explicitly scoped to the versions shown by their guides, not proven on 26B131. No reference Mac or independent review. Continued multi-app batching to reduce overhead; refresh ledger and audit sources, then remaining native apps before L09. No stage accepted yet.

## L08ag — Freeform and Journal (partial)

PR40 merged at c9707f54b9074f0e757d8637f13590feb7cfbab5 after CI 46608894200 succeeded. Rebased by creating a new branch from that merge and preserving the two research/test files from draft PR41, avoiding history rewrite. Integrated 8 source records and ten scoped claims, updated component records, relations and ledger. Reopened both independent review articles; three Apple direct retries returned HTTP 429; indexed excerpts and preceding audit remain explicitly scoped. No reference Mac or independent reviewer. CI pending. Next: other native apps, retain Freeform and Journal gaps; L08 and L09 remain open.

## L08ah — Terminal session and profile contracts (partial)

PR42 merged at 24f520a2e6c4152c9282a311b34f09897337969a after CI 46610152979 succeeded. Added eight source records, fourteen scoped claims and derived relations for Terminal. Three rolling Apple guides were directly inspected; five direct requests returned HTTP 429 and are restricted to indexed evidence. Included macOS 27 and 26.4+ scoped descriptions without inferring behavior on 26B131. Candidate policy tests and unexecuted fixtures; no reference runtime or independent reviewer. CI pending. Continue Terminal rendering and PTY/keyboard details, then remaining native apps and L09.

## L08ai — Activity Monitor, Disk Utility and Console (partial)

PR43 merged at 1970e129a16463c417b1635175ec815b438a6c30 after CI 46610612174 succeeded. Added 12 sources and 20 claims, including two explicitly Linux-only backend comparisons. Directly inspected Apple repair article dated September 14, 2026; seven other selected guide URLs returned HTTP 429 (indexed text retained); two explicit macOS 27 guides inspected via index only. Additional failed fetches of Console live messages and reports were not used. Candidate policy tests and unexecuted fixtures. No Mac runtime or independent reviewer. CI pending; continue storage and log utilities, then remaining apps and L09. No acceptance gates closed.

## L08aj — Time Machine and Migration Assistant (partial)

PR44 merged at b359788227a8ee945e7cadbe731f68595707b13b after CI 46612619664 succeeded. Added 8 source records and 20 claims, including one independent restic 0.18.0 comparison. Directly inspected two dated Apple support articles and the restic manual; several Apple regional direct fetches returned HTTP 429. Only indexed excerpts or bodies support the other cited Apple guides. MacOS 27 guide statements remain version-scoped. No reference Mac or independent reviewer. Candidate policy tests and reference fixtures are not runtime evidence. CI pending. Disk Utility and Console deeper coverage remains open; prioritized both previously inventory-only recovery apps. Continue remaining native apps and L09 without claiming stage acceptance.

## G27-01 — Current-experience priority (2026-12-01)

PR45 merged at edd5ad0d4f7fe3d5f62465a972f1502177caef82 after CI 46635712155 succeeded. User priority changed to complete the current macOS 27 experience before historical expansion. Added 6 source records, 13 scoped claims across seven existing component records, all-catalog priority queue, explicit parity gates and candidate policy tests. Direct WWDC26 State of the Union and AppKit transcripts plus Apple update article; indexed release/performance/protocol evidence. No empirical Mac measurements, independent review or D_AI execution. Do not treat priorities or candidate targets as Apple measurements. Historical and L08/L09 queues preserved; current-experience queue takes precedence. CI pending.

## G27-02 — Shell interaction and current-release deltas (partial)

G27-01 merged at c5d35b4df59abb1252d000d5c2d9cb74f2b90171 after successful CI 46637018534. Added 6 sources and twelve claims across six components. Apple background, overflow and introductory guide indexed; direct retries returned 429. Directly inspected Ars September review, reported 27.0.1 title-bar walkthrough and GNOME lifecycle guidance. Retained overflow/notch conflict instead of resolving it by assumption. Candidate state model, token gaps and Linux handoff separate from Apple claims. CI pending; no empirical Mac capture, Linux session change, or independent reviewer. Continue P0 notification/widgets, gestures, overview and material measurements.

## G27-03 — Notification, workspace and gesture contracts (partial)

PR47 merged at 607c2e37669649300866fb0a39ab6886779f4cf5 after CI 46639142776 succeeded. Added 7 source records and 15 scoped claims across six components, including four Linux-only libinput claims. Direct 27 notification/widget guides and libinput manual; three cited Apple direct opens returned HTTP 429, and the introduction/API excerpts are indexed. No claim of new Apple behavior beyond the cited scope. Added cross-component state/gesture policy, proposed fixtures and synthetic tests. No Mac capture, actual Linux changes or independent reviewer. CI pending; next P0 material and motion instrumentation, keyboard and focus. All acceptance states remain OPEN.

## G27-04 — Deep research integration: rendering, motion and calibration (partial)

PR48 merged at e71939c4b51d741a1967109b4ecdf72d9151e535 after CI 46639852326 succeeded. Deep Research returned a report but no repository writes; this integration adds 7 source records and six nonduplicate claims across four records. Apple API claims use official indexed text; direct opens failed or required JS. GTK and Qt API pages directly inspected (documented versions, not host capability). Fedora 45 GNOME Shell 51.1-1.fc45 indexed current package record; older direct overview showed Rawhide beta, so local probe mandatory. Reuse G27-01 and L07b evidence without duplication. Added machine-readable unknown reference tokens, capture protocol and synthetic policy checks. No reference measurements, runtime adapter or host change, independent review or D_AI execution. CI pending. G27-05 calibration is blocked on hardware; continue parallel documentary coverage without promoting unknown values.

## G27-06 — Shared controls and interaction semantics (partial)

PR49 merge confirmed at 6b229a548e96af32561838411ac89b012ef0565f. Added 9 sources and 12 scoped claims across seven existing records. Direct WWDC26 search transcript, GTK input guide, libadwaita 1.10 signal and Qt 6.11.3 Popup docs; Apple HIG indexed text, canonical pages JS-only for sheets/popovers/alerts/menus. Full Keyboard Access 27 direct fetch returned 429; no new assertion attributed to that guide. D_AI README reviewed for evidence, task acceptance and explicit capability limits; no runtime or subagents executed. Independent control catalog, response/focus/search model, fixtures and tests; all empirical acceptance OPEN. G27-05 remains hardware-blocked. CI pending. Next: typography, icon assets, scaling, Arabic/RTL and display behavior.

## G27-07 — Typography, iconography, scaling and RTL (partial)

PR50 merged at 300cb35e0f33914c4f5c107ed9db003a8ce4ca37 after CI 46643108326 passed. Added 10 source records and 15 scoped claims across seven components; reused existing typography and RTL HIG URLs, directly retrieved their Markdown. Direct Icon Composer, GTK/Pango, Qt and upstream asset license pages. Apple 27 text-size guide UK/NZ direct requests returned 429; indexed guidance only. Published text-style values are separate from unknown runtime metrics. Independent asset selection, scale/RTL policy and measurement fixtures; no font/icon redistribution, Mac capture, actual Fedora changes or independent reviewer. CI pending; next P0 Finder/file interactions and System Settings. G27-05 empirical gate remains open.

## G27-08 — Finder interaction and file-operation handoff (partial)

PR51 merged at 817f180b89df09b20dfc4011efd205aa91b82221 after CI 46644032822 succeeded. Added 9 sources and 12 scoped nonduplicate claims across six components. Direct 27 sidebar guide and GIO move/replace/trash docs; Finder settings, toolbar, path, tags, Quick Look and introductory organization guide direct requests returned HTTP 429, so only indexed statements used for those. Existing L08a–c records reused. Candidate view, preview, transfer and conflict policies, fixtures and tests; no runtime Mac/Linux equivalence, independent review or D_AI runtime. All acceptance OPEN. CI pending. Next System Settings; calibration G27-05 remains blocked.

## G27-09 — Settings and service-binding contracts (partial)

PR52 merged at 47823913d3ae6c4ae39d76163e1b9ebc45c7ea2a after CI 46711766224 succeeded. Added 6 sources and 12 scoped claims across three records. Direct Apple 27 Appearance guide, GIO and NetworkManager API documents; Apple upgrade route indexed only. Apple general settings, Dock and guide overview direct requests returned 429. No full inventory of Apple pane order or defaults claimed. Candidate pane map, settings ownership and rollback policies, reference fixtures and synthetic tests. No live host mutations, actual Apple measurements or independent review. CI pending; G27-05 remains open. Next P0 System Settings per-pane depth and accessibility/keyboard, then Spotlight and essential apps.

## G27-10 — Keyboard and accessibility contracts (partial)

PR53 merged at f967b5e5f8b5edfd6098dcbce8b04248a482f483 after CI 46713465839 passed. Added 9 sources and 15 scoped claims across six components. Direct explicit 27 Full Keyboard Access and intro guides; direct rolling Apple shortcuts and accessibility settings guides; 27 keyboard settings indexed only, direct 429. GTK, portal, AT-SPI and Orca documents directly inspected. No actual host bindings or reference Mac capture. Independent shortcut inventory, ownership/conflict policy and synthetic tests; empirical acceptance OPEN. CI pending. Next Spotlight, launcher and search actions; hardware calibration G27-05 remains open.

## G27-11 — Spotlight, Apps, clipboard and actions (partial)

PR54 merged at a7fbbbec7c286a2b46de33e7f8d43bfd498b00d5 after CI 46715089228 passed. Added 8 sources and 15 scoped claims across seven components. Direct Apple 27 overview (IE) and actions guides, GNOME/GIO/GDK, XML-derived Wayland staging protocol; Apple shortcut article indexed; clipboard-history detail/keyboard/Apps guide direct retrieval limited by HTTP 429. No claims about clipboard retention or exact search ranking. Mutter 51 support table is secondary evidence, not a host probe. Added independent provider/action/clipboard contracts, candidate inventory and tests. No runtime Mac or Linux measurement, independent reviewer or D_AI runtime. CI pending. All empirical acceptance OPEN. Next P0 boot-to-session/login/lock and power lifecycle; G27-05 remains open.

## G27-12 — Lifecycle and power (partial)

G27-11 merged at aa850e24dab36f57f0e5fa7e3ece4508df922f15 after successful Verify Media run 46717404709. Added 30 candidate capabilities, 42 unexecuted fixtures, 13 indexed source records and scoped claims across seven records, and seven synthetic policy tests. Apple full lock/sleep pages returned 429; claims use indexed evidence only. CI, paired runtime capture and independent review pending. G27-05 remains open. Next: display/hardware integration and remaining apps/services.

## G27-13 — External research federation, release deltas and display contracts (partial)

G27-12 merged at b0f94807ea49b97177e971e9bdd7b53bef0b9044 after successful Verify Media run 46720482392. G27-13 adds 48 external sources, 13 direct editorial image links inspected visually, 155 named gallery selectors, 378 component-to-source routes, 20 release-ledger rows including beta exclusion, nine editorial observations, ten display domains and five benchmark source profiles. 37 component rows have direct editorial image links, 78 have gallery selectors only, 263 have neither. No point-build calibration or independent review. Apple display page returned 429; indexed evidence marked separately. CI pending. Next: resolve gallery individual media URLs; deepen app and service records; capture reference hardware.

## G27-14 — Typed evidence (partial)

PR #57 merged at beffb8fcfeb8c72e9072befc424c2bb714e13d84 after successful Verify Media run 46724264980. G27-14 reconstructs findings from Deep Research report (original delta files not available in this session). 15 new source entries, 2 direct editorial image URLs from report, 19 claims, 57 linked components, 378 provisionally typed rows. Apple AppKit transcript independently re-read, HIG indexed. Release notes cached beta title conflict, MacStories page 12 inaccessible, remaining direct gallery URL extraction unresolved. No native capture, runtime acceptance, independent reviewer, host changes, D_AI execution. CI pending.

## G27-15 — Native apps and gallery resolver (partial)

PR #58 merged at 8e0160ce2d6ba61672da7a9e8362759ac054678d after Verify Media 46727652695 success. Supplemental 12 source records, 19 state fixtures, 13 existing components, Stickies candidate, 2 exact Apple image URLs with failed retrieval, offline gallery parser and 7 synthetic tests. Publisher HTML unavailable (web cache miss, sandbox DNS failure), zero resolved gallery media. Catalog unchanged at 378; all acceptance OPEN. CI pending. Next integrate Stickies and resolve real gallery HTML.

## G27-16 — Scoped native inventory (partial)

PR #59 merged at a81c44a1ca1250958f46b7a793361a8a53a879bd after Verify Media 46735339238 success. 12 application records added to canonical catalog (390 total), 12 scoped claims and source records, Stickies gallery selector mapped, queues and typed evidence migrated. Five current-guide entries, five optional apps and two legacy profiles; AirPort discontinued after macOS 26, Intel Boot Camp not mandatory. Direct Apple page fetch failures; indexed official snippets only. All acceptance OPEN; no new resolved gallery images, native capture or independent review. CI pending.

## G27-17 — Control microstates (partial)

PR #60 merged at 13515df756841f047e32db72b2dff6b535cf6246 after Verify Media 46751484409 success. 14 new scoped claims and sources, 24 relations, 16 component records, 38 proposed fixtures for 16 existing controls, six synthetic tests. Registry 712 sources / 1171 claims / 1325 relations; federated source directory 89. Apple indexed API/HIG excerpts checked; not direct native observation. No new image binary, host tests, independent review or D_AI runtime. CI pending.

## G27-18 — Visual reference audit and measurement protocol (partial)

[Visual measurement and source audit](G27_18_VISUAL_MEASUREMENT.md). 35 new source records, 15 claims and 84 evidence relations; 52 component records extended. Global registries: 747 sources / 1186 claims / 1409 relations; federated source directory 124. 15 direct editorial images retained as link-only; 4 new reference image links (one official Apple UI Kit preview and three extracted icon preview paths). **156 legacy 512 Pixels selectors marked UNVERIFIED_ROUTE; verified media from that route remains zero** because the current parent index lists macOS 26 as newest and the macOS 27 target route could not be verified. 45 visual measurement fixtures proposed; 0 reference captures, 0 target captures, 0 accepted. Apple HIG typography values and AppKit coordinate conversion added as design references, not measurements of every stock app. External catalog license mismatch documented; no third-party scripts run. No native Mac, host changes, independent reviewer or D_AI runtime. CI passed; PR #62 merged to main.

## G27-19 — Window chrome, toolbars, sidebars and Liquid Glass

[G27-19 detailed contract](G27_19_WINDOW_GLASS_CHROME.md) · [machine-readable contracts and 44 fixtures](23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json). Added 16 official source records, 15 claims, 28 component cross-references and 44 proposed fixtures. Global registries: 763 sources / 1201 claims / 1489 relations; source directory 140; components 390. Apple WWDC26 22:43–24:18 and HIG/AppKit docs verified at the documentation level: edge-to-edge sidebars, accent tint, Show Borders, uniform tighter window radius, automatic toolbar scroll-edge effect, toolbar enum and overflow/grouping semantics, RTL titlebar direction. No numeric radius, toolbar height, sidebar width, blur or timing inferred. 0 reference captures, 0 target captures, 0 accepted. CI passed; PR #63 merged to main.

## G27-20 — Menu bar, app menus and status extras

[Menu bar and menu specification](G27_20_MENU_BAR_MENUS.md) · [machine-readable contract and 44 fixtures](23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json). Added 15 official source records, 13 claims, 37 evidence relations and 15 component cross-references. Global registries: 778 sources / 1214 claims / 1526 relations; federated source directory 155. Corrects menu-icon assumption: NSMenuItem image visibility defaults to automatic, not universally hidden. Covers menu ordering, app/File/View/Window menu responsibilities, menu lifecycle, RTL key equivalents, status-item width/overflow/persistence, MenuBarExtra styles and full-screen presentation constraints. 44 fixtures unexecuted; 0 native reference captures, 0 target captures, 0 accepted. CI passed; PR #64 merged to main.

## G27-21 — Dock, Control Center, Notification Center, Spotlight and Siri AI

[G27-21 detailed specification](G27_21_DOCK_OVERLAYS_SPOTLIGHT.md) · [machine-readable contracts and 67 fixtures](23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json). Added 26 source records, 23 claims, 88 relations and 27 component cross-references. Global registries: 804 sources / 1237 claims / 1614 relations; federated source directory 181; components 390. Covers Dock settings and NSDockTile behavior, Control Center customization and privacy indicators, Notification Center gestures/stacks/permissions/interruption levels/Apple Intelligence summaries, Spotlight browse modes and private on-device indexing, Siri AI hardware/region/language gates, and native Mac-authored Live Activities as macOS 27.3+ only; iPhone-mirrored Live Activities are supported from macOS Tahoe 26+. Apple Intelligence supports 16 published languages; Siri AI beta supports six; Arabic is absent from both lists. 67 fixtures unexecuted; 0 reference captures, 0 target captures, 0 accepted. CI passed; PR #65 merged to main.

## G27-22 — Continuity, cross-device behavior and iCloud

[Detailed specification, compatibility matrix and exact image references](G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts and 84 fixtures](23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json). Added 29 source records, 51 claims, 119 evidence relations and 26 component records. Global registries: 833 sources / 1288 claims / 1733 relations; federated source directory 210; components 390. Covers feature-specific compatibility, Handoff, Universal Clipboard, AirDrop encryption/code/30-day trust, Universal Control topology, Sidecar direct touch and gesture APIs, iPhone Mirroring resize/model exclusions, Continuity Camera, AirPlay Receiver policies, iCloud Drive hydration/deletion/sharing, Auto Unlock and Instant Hotspot carrier gates. Sixteen exact image links are release-scoped; none is calibrated to 26B131. 84 fixtures unexecuted; 0 reference captures, 0 target captures, 0 accepted. No native Mac or independent reviewer. CI passed; PR #66 merged to main.

## G27-23 — Native application workflows and macOS 27 deltas

[Eight-app workflow specification and exact image links](G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable source/claim/image contracts and 68 fixtures](23_DESIGN_TOKENS/g27-23-native-app-contracts.json). Added 30 federated source routes (plus one existing-source bridge into the global registry), 28 claims, 35 evidence relations, 12 exact image references and 68 proposed app fixtures. Current global registries: **864 sources / 1316 claims / 1768 relations**; source directory **242**; components **390**. Visual graph: 27 directly inspected image links, 156 legacy gallery selectors remain unverified, 41 components now have direct uncalibrated imagery, 73 retain only unverified gallery selectors, 6 have reference-only assets, and 270 remain without a component image. Official direct images are separated from editorial/beta imagery. Covers Finder AI filename suggestions and column sizing; Safari topic groups, Notify Me, Describe Extension and tab retention; Mail Priority, summaries, Smart Reply and categories; Calendar natural-language events and scheduled Reminders; Notes audio/transcripts, Markdown and math; Photos Clean Up/Extend/Reframe, crop preservation, SynthID and Shared Albums; Preview PDF/3D USD workflows; Activity Monitor pane coverage. All 68 fixtures remain OPEN; 0 reference captures, 0 target captures, 0 measured values and 0 accepted results. Safari topic-group threshold discrepancy (Apple says 2+, one reviewer observed 3) remains unresolved. No native Mac or independent reviewer; no host changes and no D_AI runtime.

## G27-24 — Security, privacy and trust boundaries (partial)

[Full G27-24 specification](G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Added 33 sources, 32 source-linked claims and three canonical components: Full Disk Access, Lockdown Mode and Application Firewall. The 17 existing security records now carry G27-24 claim/source links. Registries: **393 components; 897 global sources / 1348 claims / 1834 relations; 275 external source routes; 222 typed claims**. Added 53 fixtures (47 stable-scope, 1 synthetic-only, 4 macOS 27.3 beta-only, 1 policy-review-only); all NOT RUN and OPEN. Latest stable checked 2026-12-02 remains 27.2.1 / 26B131; 27.3 beta 2 permissions are explicitly future-only. Linux mapping describes independent candidates only. No Mac reference capture, Fedora host probe, independent reviewer or D_AI runtime. No host settings, permissions, encryption or firewall were changed. CI pending.
