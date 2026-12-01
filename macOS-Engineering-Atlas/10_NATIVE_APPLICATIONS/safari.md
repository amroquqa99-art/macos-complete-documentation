# `app.safari` — Safari

| # | Field | العربية / English |
|---|---|---|
| 1–5 | identity, purpose, location, history | المتصفح المدمج في macOS، يفتح صفحات الويب والخدمات المرتبطة. يتضمّن القسمَ السابق لهذا السجل وصفًا مختصرًا فقط؛ هذا السجل يحمل التفصيل. / Built-in web browser; the catalog entry's one-line description is superseded by this record. |
| 6–9 | appearance, geometry, materials, layers | شريط أدوات أعلى النافذة وحقل «Smart Search» أعلى المحتوى؛ الشريط الجانبي يعرض Bookmarks وReading List وTab Groups. لا قياسات هندسية في هذا السجل؛ تقرأ من البناء المرجعي عند التوفّر. / Toolbar with a Smart Search field and an optional sidebar. Geometries are unmeasured here; capture them on the reference build. |
| 10–14 | states, triggers, transitions, inputs, outputs | مفتاح نافذة عادية `Command-N`، ومتصفح خاص `Shift-Command-N` لا يحفظ السجل أو الكوكيز أو الإكمال التلقائي للجلسة. `Command-T` يفتح تبويبًا و`Command-W` يغلقه؛ `Command-Shift-T` يعيد آخر تبويب مغلق. الانتقال بين التبويبات بـ`Command-Shift-]`/`[`. التكبير بـ`Command-+`/`-` و`Command-0` يعيد الحجم الافتراضي. / Normal and private windows are distinct; tab open/close/reopen and navigation are documented along with zoom. |
| 15–16 | motion, sound | لا حركة ولا صوتًا منسوبًا إلى Safari في المصادر المستشهدة. / No animation or sound is attributed in the cited sources. |
| 17–19 | dependencies, relations, public APIs | تخدم المزامنة عبر Apple Account: التبويبات المفتوحة وReading List والمواقع المرجعية وTab Groups. يتفاعل مع Spotlight للبحث في الإشارات المرجعية، ومع Markup عند التعليق على الملفات. / iCloud sync covers tabs, Reading List, bookmarks and Tab Groups; Search and Markup are separate integration surfaces. |
| 20–23 | edge cases, preferences, accessibility, variants | التبويب المثبَّت يبقى مفتوحًا ويصغر إلى أيقونة الموقع ويعاد فتحه عند التشغيل؛ Reader يجرّد الإعلانات والأشرطة الجانبية والتنقّل دون تغيير عنوان الصفحة؛ البحث داخل الصفحة يسلّم «كل تطابق» ثم `Return` يتنقل بينها. عدم اتّصال الشبكة يمنع تحميل الصفحة لكن قائمة القراءة تبقى متاحة دون اتصال. / Pinned tabs, Reader view, in-page find and offline Reading List have separate conditions. |
| 24–25 | implementation requirements, algorithms | إن أُعيد التنفيذ: حفظ هوية التبويب/المجموعة منفصلةً عن محتوى الصفحة؛ عدم خلط حالة الجلسة الخاصة بحالة المزامنة؛ إظهار سبب الفشل للشبكة منفصلاً عن خطأ الصفحة. / Separate per-tab identity, session privacy and sync state; surface network failures apart from page errors. |
| 26–29 | evidence, verification, acceptance, sources | اختبر التنقل على `26B131` داخل VM: افتح صفحة محلية، ثم صفحة عبر الشبكة، ثم عطّل الشبكة وسجّل رسالة الفشل وأعِد الاتصال. قارن نافذة عادية وأخرى خاصة بنفس الموقع. افحص ظهور التبويب المثبَّت بعد إعادة التشغيل. / Inside a VM: open a local page, then a network page, then disable the network, record the failure message and re-enable it; compare a normal window with a private window on the same site; verify pinned-tab persistence after relaunch.al, network and offline failures; compare normal with private windows; verify pinned-tab persistence. |
| 30–32 | confidence, unknowns, limitations | `VERIFIED_OFFICIAL` للسلوك الموصوف في مصادر Apple؛ الأرقام والهندسة وأي ميزة تعتمد على Apple Intelligence أو iCloud+ تظلّ بانتظار رصد على البناء المرجعي. / Documented behavior is sourced; metrics, geometry, intelligence and iCloud+ features await reference capture. |

**الأدلة / Evidence:** `app.feature.safari`, `app.feature.safari-navigation`, `app.feature.safari-organize`, `app.feature.safari-reading`, `app.feature.safari-sync`, `app.feature.safari-intelligence`. [سجل الأدلة / Registry](../SOURCES.json).

## L08r — Profiles, private sessions and shared tab groups (partial)

- `safari.l08r-profile-history`: From Safari 17, histories, site storage and tab groups are separated by profile.
- `safari.l08r-profile-shared`: AutoFill, passwords, security, website and privacy settings are shared across profiles.
- `safari.l08r-profile-bookmarks`: Bookmarks are generally accessible across profiles; the favorites bar depends on the selected folder, and private windows use the default profile's bar.
- `safari.l08r-profile-extensions`: Installed extensions are available across profiles, with enablement separately controlled.
- `safari.l08r-profile-focus`: A Focus filter can select a profile; profile sync requires Safari 17 or later, same Apple Account and Safari iCloud enabled.
- `safari.l08r-profile-delete`: Deletion removes associated tabs, history and site data, and closes its open sites.
- `safari.l08r-private-isolation`: Private browsing separates browsing initiated in different tabs and does not sync browsing details or hand off private windows.
- `safari.l08r-private-downloads`: Private downloads are omitted from the browser download list; this does not imply deletion of saved files.
- `safari.l08r-private-reload`: A page affected by privacy protection can be reloaded with reduced protections.
- `safari.l08r-private-lock`: Optional password or Touch ID gating, manual lock-all, and automatic locking on screen lock or inactivity are documented; duration unspecified.
- `safari.l08r-group-move`: A context menu moves a tab to a chosen group; the 27 guide also describes eligibility-gated topic organization.
- `safari.l08r-group-pin`: Pinned sites are scoped to tab groups.
- `safari.l08r-group-share`: Sharing requires Apple Account, Safari iCloud and two-factor authentication; participants can modify tabs, with a maximum of 100 participants.
- `safari.l08r-group-revoke`: The sharing UI allows adding or removing participants and stopping sharing; Messages receives activity updates.
- `safari.l08r-sync-settings`: The iCloud guide lists start-page and per-site preferences among synced settings but excludes sensitive camera and location permissions.
- `safari.l08r-gtk-session`: WebKitGTK 6.0 migration guidance describes persistent and ephemeral NetworkSession instances assigned to views at construction; multiple views may share a session.
- `safari.l08r-gtk-sandbox`: The migration guide describes mandatory web process sandboxing and cross-site process swapping for the new API.

Independent Linux proposal: assign explicit persistent session identities and storage roots per profile; allocate an independent ephemeral session for each independently initiated private tab, without persisting app-owned history or session restore. Related windows/popups require separately tested origin and opener semantics. Keep credential sharing explicit; profile separation is not OS-user isolation. Preserve user-requested downloads separately from browser history. Gate shared-group writes at the service boundary and exclude private sessions from sync. WebKitGTK migration documentation is an API candidate, not a guarantee of Safari parity. See [fixtures](../25_TEST_SCENARIOS/safari-l08r.md).

Research 2026-11-30: searches Apple Safari profiles cookies history tab groups private browsing lock windows; shared tab groups participants; WebKitGTK NetworkSession ephemeral. Apple profile and lock/share full indexed sections, remaining scoped excerpts; five direct Apple fetches returned HTTP 429. WebKitGTK 2.39.90 migration guide directly read, lines 30–48. Regional copies are not independent. No Mac runtime, independent reviewer or actual WebKitGTK integration. Unknown: exact timeout, popup/session boundaries, storage forensic behavior, profile deletion synchronization, shared-group conflict resolution, accessibility and visual geometry. Next: Safari extensions, web apps and tracking protections.

## L08s — Web apps, extensions, tracking prevention and downloads (partial)

- `safari.l08s-app-storage`: Since macOS 14, installed web apps have separate browsing history, cookies, website data and settings from Safari.
- `safari.l08s-app-install`: Add to Dock saves the app in the home Applications folder; Dock and Spotlight launch it, and Finder can remove it.
- `safari.l08s-app-controls`: App-specific settings include name, URL, icon, navigation controls, title-bar color and website data clearing.
- `safari.l08s-app-notify`: Web app notifications require permission; requesting permission within the app enables its Dock unread badge and app-named notification settings.
- `safari.l08s-ext-profile`: New profiles have extensions disabled initially; default and other profiles expose separate enablement settings.
- `safari.l08s-ext-private`: Since macOS 14, extensions requiring website access are disabled in private windows by default; explicit private authorization and website-level access controls are available.
- `safari.l08s-ext-sync`: Compatible extensions can be shared across devices since macOS 13; installation and removal are per device, while enablement changes synchronize.
- `safari.l08s-describe-gate`: Describe an Extension requires macOS 27 and Apple Intelligence, checks for existing matches, and verifies whether a described extension can be created.
- `safari.l08s-describe-limits`: Described extensions cannot fetch remote content, use external services or read Mac files; trial and permission review precede saving, which enables the extension.
- `safari.l08s-site-sync`: Website preferences can sync across eligible Apple devices; page zoom sync is limited to Macs and iPads, while camera and microphone permissions are excluded.
- `safari.l08s-cookie-block`: Safari 13.1 shipped default cross-site cookie blocking, with redirect-chain blocking retained and user-controlled Storage Access API support.
- `safari.l08s-storage-cap`: The March 2020 ITP design deletes script-writable website storage after seven days of Safari use without interaction on that site; the home-screen web-app exception described there is historical, not a Mac web-app parity assertion.
- `safari.l08s-identity-block`: The October 2026 WebKit report describes domain-level network blocking of identity-resolution infrastructure in OS 27 to limit cross-site tracking.
- `safari.l08s-download-controls`: The download list supports pause, resume, file location and removal of list entries; default list expiry is one day.
- `safari.l08s-download-duplicate`: The 27 guide states that an older duplicate download can be removed; its duplicate identification algorithm and deletion semantics remain unmeasured.

Independent Linux proposal: represent installed web apps by durable app identity and independent storage, separate notification permission from browser permission, and enforce extension capabilities at the execution boundary. Generated extensions must have deny-by-default network, external service and filesystem capabilities; static review alone is not sufficient. Use a real browser engine's tracking protection rather than a hand-written domain blacklist; maintain versioned evidence and compatibility tests. Separate download list metadata from user files and require confirmation before destructive deduplication (candidate safety deviation, not asserted Apple behavior). See [reference fixtures](../25_TEST_SCENARIOS/safari-l08s.md).

Research 2026-11-30: searched Apple Safari web apps Add to Dock, extensions private permission, website settings, downloads, WebKit tracking prevention and identity resolution. Directly inspected Apple 104996 (lines 28–88), 102343 (28–101), 27 downloads (101–139), WebKit March 2020 article (12–61) and October 2026 article (28–38). 27 website settings direct fetch returned HTTP 429; limited to indexed excerpt. All sources first-party Apple/WebKit, not independent observations. Unknown: initial cookie import, app URL boundary navigation, notification badge timing, extension sandbox guarantees, exact duplicate detection, decompression settings and Reader behavior. No Mac runtime or independent reviewer.

## L08t — Reading, history and data portability (partial)

- `safari.l08t-offline`: Individual offline saving and an automatic offline-saving preference are separate operations.
- `safari.l08t-reading-input`: Shift-click adds the linked page to Reading List; swiping or the context menu permits saving offline or removing an entry.
- `safari.l08t-reading-state`: The list can filter unread items, manually change read status, and proceed to the next page by scrolling past the current page.
- `safari.l08t-topics`: The guide describes suggested topics for three or more related saved pages or bookmarks, subject to Apple Intelligence eligibility.
- `safari.l08t-reader-eligibility`: Reader is offered only for a supported article and can be exited with Escape.
- `safari.l08t-reader-style`: Reader remembers the last selected theme, typeface and size.
- `safari.l08t-reader-summary`: Long articles may show a contents list and summary; Apple Intelligence summarization is available only where supported.
- `safari.l08t-history-scope`: History clearing removes records within the selected period, propagates to Safari-enabled iCloud devices, and cannot erase records maintained independently by sites.
- `safari.l08t-history-metadata`: Affected browsing metadata includes navigation lists, recent searches, page snapshots and download-list entries; downloaded files remain.
- `safari.l08t-cookies`: Individual sites or all sites may be selected for data removal; this can sign users out or affect other apps.
- `safari.l08t-restore`: History offers separate commands to reopen a last closed tab, a last closed window or all windows from the previous session.
- `safari.l08t-autofill`: Contacts, credentials, payment cards and other forms have separate AutoFill settings; compatible Touch ID can authorize credential or card filling.
- `safari.l08t-migration`: File or folder import supports bookmarks, history, extensions, cards and passwords; exported source data may be unencrypted.
- `safari.l08t-distraction`: Distraction Control highlights selectable items and allows restoring them; Apple describes it as better suited to relatively stable page elements.
- `safari.l08t-readability-security`: Mozilla Readability recommends sanitizing untrusted input/output and keeping script execution disabled; article extraction itself is not a security boundary.

Independent Linux design: separate reading-list entry identity, read status and offline snapshot availability. Stage snapshot writes before advertising offline readiness. Render extracted articles in a restricted origin with scripts disabled, independently sanitize content, and block remote resources by default in offline mode; Mozilla Readability is a candidate, not Apple Reader internals. Distinguish reversible hidden-item preferences from content blocking. Clear selected browser metadata without deleting user-owned downloads; communicate sync propagation and the limits of remote erasure. Treat credential/card import as a sensitive operation, never log raw values and do not automatically delete source files. See [fixtures](../25_TEST_SCENARIOS/safari-l08t.md).

Research 2026-11-30: searched Apple Safari Reading List offline, Reader fonts, history metadata, site cookies, restore closed windows, AutoFill and browsing-data import; Mozilla Readability sanitization. Indexed full guide text and scoped excerpts read; direct Apple 120682 returned HTTP 429. Mozilla documentation supports independent implementation only; no independent verification of Safari behavior. Unknown: exact article extraction algorithm, offline asset completeness, stale snapshot handling, profile-specific deletion scope, session restoration crash behavior, migration fidelity, bookmark management details, accessibility and animation metrics. No Mac runtime or independent reviewer.

## G27-23 — Safari 27 AI tab organization and page monitoring

- `g27-23.safari-auto-topic-groups`: Safari Settings > Tabs > Organize tabs offers Automatically Create Topics, Show Related Tabs or Never. AI topic groups are distinct from manual Tab Groups.
- `g27-23.safari-notify-me`: Page menu > Notify Me accepts a natural-language page-change condition and schedule, then raises a Safari notification. Test permission, static pages and authenticated/dynamic pages separately.
- `g27-23.safari-describe-extension`: natural-language custom-extension creation must be reviewable; generated code/privileges are not automatically trusted.
- `g27-23.safari-tab-retention-layout`: automatic tab closure is one day, one week, one month or manual. Separate/Compact layout, tab-bar color, title visibility and new-tab activation are independent settings.
- `g27-23.apple-intelligence-eligibility`: check hardware, language, region and feature-specific quota/eligibility.
- `g27-23.safari-notify-me-review-limits`: Ars review reports hourly as the fastest observed schedule and limitations on login/dynamic pages; reviewer observation only.
- `g27-23.safari-topic-threshold-conflict`: Apple guide says two or more related tabs can trigger a topic; Ars observed at least three. Preserve as unresolved until native test.

[Full G27-23 native-app workflows and exact image references](../G27_23_NATIVE_APP_WORKFLOWS.md) · [Machine-readable contracts and fixtures](../23_DESIGN_TOKENS/g27-23-native-app-contracts.json).
