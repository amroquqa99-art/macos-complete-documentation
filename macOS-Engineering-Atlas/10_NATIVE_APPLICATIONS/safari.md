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
