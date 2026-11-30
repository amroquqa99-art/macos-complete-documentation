# `app.contacts` — Contacts

**السلوك الموثّق / Documented scope.** يدير بيانات الأشخاص والشركات. / Manages people and company contact data.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** أنشئ ثم عدّل جهة اتصال اصطناعية وتحقق من العرض دون بيانات شخصية. / Create and edit a synthetic contact.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.contacts`. [سجل الأدلة / Registry](../SOURCES.json).

## L08x — Account identity, linking, lists and vCard interchange (partial)

- `contacts.l08x-link`: Linking cards from separate accounts presents combined information while preserving the individual account cards.
- `contacts.l08x-linked-edit`: Editing a linked card propagates contact-information changes to the listed accounts; changing its image does not update all account images.
- `contacts.l08x-unlink`: Cards may be unlinked individually; removing an account unlinks its cards and removes only those belonging to that account.
- `contacts.l08x-merge`: Merging duplicates within an account combines unique information into one card.
- `contacts.l08x-account-disable`: Disabling an account temporarily removes its contacts from the Mac view; reenabling restores access. Server fetch interval is configurable.
- `contacts.l08x-default-account`: With multiple accounts, new cards are created in the selected default account.
- `contacts.l08x-import`: Import accepts VCF, ABBU, LDIF and delimited text; importing an ABBU archive replaces current contact information.
- `contacts.l08x-duplicate-choice`: Import review offers retaining the old card, replacing it, keeping both or merging information; the choice can be applied individually or in bulk.
- `contacts.l08x-list-scope`: Ordinary lists accept explicit memberships; removal from the list is distinct from deleting the contact. Exchange folder membership is limited to one folder.
- `contacts.l08x-nested-list`: Lists can be nested by dragging one onto another; removing the sublist relationship is a separate operation.
- `contacts.l08x-smart`: Smart Lists dynamically evaluate any/all conditions across accounts and do not accept direct membership edits.
- `contacts.l08x-last-import`: Last Import is a built-in Smart List for the most recent imported contacts.
- `contacts.l08x-distribution`: Per-list default email, telephone and street address can be selected for members; the dialog is organized by account.
- `contacts.l08x-vcard-format`: Default export format is vCard 3.0; vCard 2.1 has selectable encoding.
- `contacts.l08x-vcard-privacy`: Export settings control notes and images; the private personal card option allows choosing which of its fields are shared.
- `contacts.l08x-rfc-identity`: In vCard 4.0, UID identifies the represented entity, REV is revision timestamp metadata, and equivalent UIDs must match during synchronization.

Independent Linux design: retain account-scoped card identities and provenance when projecting a linked person; same-account merges require explicit review. Enforce provider write capabilities before propagating edits. Separate ordinary membership edges from dynamic query results, reject cyclic sublist edges, and model Exchange folder restrictions separately. Stage archive replacement with preview, verified backup and explicit confirmation; never conflate account removal with remote deletion. Redact private export fields before serialization. RFC 6350 concerns vCard 4.0; it is not evidence that Apple exports that version. See [fixtures](../25_TEST_SCENARIOS/contacts-l08x.md).

Research 2026-11-30: searched Apple Contacts link merge duplicate cards, account default, smart lists, distribution, archive import and vCard privacy; RFC 6350 UID and REV. Read indexed full sections and settings tables; four direct Apple requests (duplicate import, export, lists and distribution) returned HTTP 429. No claim about export archive format beyond documented import or unsupported vCard versions. RFC direct HTML lines 2393–2403,2450–2462,2748–2752 checked. No independent Apple behavioral source or runtime. Unknown: field-level conflict resolution, linked image propagation details, cross-account partial failures, archive recovery, locale collation, sync races, accessibility and actual provider capability matrix.

## L08y — Printing and directory output (partial)

- `contacts.l08y-address-filter`: Label and envelope output excludes cards without postal addresses.
- `contacts.l08y-label-layout`: Label layouts include standard sheets and custom dimensions; ordering can use name or postal code.
- `contacts.l08y-envelope`: Envelope layouts support regional standards, custom sizes, orientation and selection of one address type or all addresses.
- `contacts.l08y-return`: Return address must be present on the personal contact card.
- `contacts.l08y-list`: List output allows selection of contact attributes, paper size and orientation; PDF export is also available.
- `contacts.l08y-directory`: Network directory entries cannot be printed directly; they must first be copied into another account.

Independent Linux proposal: build a print preview from selected fields and explicit address selections; do not silently copy directory records into writable accounts. Validate dimensions and printable area before rendering. Reference geometry and typography remain unmeasured. Research 2026-11-30: indexed macOS 27 Apple guide, query `site:support.apple.com/guide/contacts mac print labels envelopes my card directory contacts maps birthdays`. Regional rolling guide corroborates wording but is not independent. No direct page fetch or runtime claimed. See [fixtures](../25_TEST_SCENARIOS/contacts-l08y.md).

## L08z — Personal identity, directory lookup and system projections (partial)

- `contacts.l08z-name-order`: Display name order and alphabetic sort key are separately configurable; name order also changes the contact-card template.
- `contacts.l08z-short-name`: Short names affect apps such as Mail; nickname preference and suggestions from other apps are configurable.
- `contacts.l08z-directory-query`: Network directory entries appear on search, require a server connection, and Exchange limits results to 100 contacts.
- `contacts.l08z-directory-copy`: A directory entry can be dragged to a non-directory list; direct printing from directory is unavailable.
- `contacts.l08z-mycard`: Setup creates a personal card; the selected My Card is designated across devices using the same Apple Account and iCloud Contacts.
- `contacts.l08z-relationship`: The Related Name field on My Card identifies relationships for Siri.
- `contacts.l08z-address-format`: Individual address labels allow a region-specific display format; General settings supply the default format.
- `contacts.l08z-lunar-birthday`: Contact birthdays may be expressed in Chinese, Hebrew or Islamic lunar calendars.
- `contacts.l08z-birthday-projection`: Calendar derives birthdays from Contacts, updates them automatically, and does not support editing them directly; Google accounts may expose a separate birthday calendar.
- `contacts.l08z-privacy`: Privacy & Security > Contacts provides per-app access switches.
- `contacts.l08z-api-keys`: The public unifiedContacts method, available from macOS 10.11, takes a contact predicate and an explicit list of properties to fetch.
- `contacts.l08z-api-identity`: Unification may return identifiers different from those supplied in the predicate; compound predicates are unsupported by this API.

Independent Linux proposal: store name display order independently of sort order and preserve structured address fields when selecting a region-specific presentation. Directory queries must distinguish offline from empty results and require explicit confirmation to copy into a writable account. Project birthdays as read-only events with stable source identity and explicit calendar-system metadata; do not approximate lunar conversion with Gregorian arithmetic. Enforce app-scoped read permissions, request minimal fields and invalidate cached results on revocation. A unified view identifier must not be assumed identical to its component card identifiers. The public Contacts API does not establish Apple's private storage schema. See [fixtures](../25_TEST_SCENARIOS/contacts-l08z.md).

Research 2026-11-30: indexed Apple guides for Mac general settings, network directory, My Card, address formats, birthdays, Calendar and privacy. Direct My Card (IS and AE), birthdays and email-list guide requests returned HTTP 429; no email-list behavior inferred from title alone. Apple Developer unifiedContacts Markdown read directly, lines 2–8 and 25–50. Sources are first-party, not independent observations. Unknown: exact offline caching, sorting/collation, lunar leap month handling, birthday refresh timing, My Card conflict policy, real permission revocation, Mail/Phone actions and accessibility. No reference Mac or independent reviewer.
