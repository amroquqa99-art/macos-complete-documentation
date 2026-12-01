# L08ag — Freeform and Journal research staging (2026-12-01)

Status: partial, not accepted. Base main e334cdf094833fddeb0f14019dcdc547b0fac88f. PR #40 head c6f8a9a825d801ae4fe3007c4ad0487a3545db83 had CI 46607538239 in progress at inspection. This branch deliberately avoids the shared registry, relations, ledger and checkpoint files until PR #40 resolves. These are scoped research entries awaiting integration, not new registry IDs or evidence-edge counts.

## Evidence and engineering contracts

| Candidate | Source and locator | Scope / evidence type | Supported behavior |
|---|---|---|---|
| FF-01 | [Apple lock guide](https://support.apple.com/en-ph/guide/freeform/frfmf86d53af/mac), final note | Rolling guide, indexed full body | An object must be unlocked before moving, cutting, copying, resizing, rotating or aligning; grouping and changing stacking order are also restricted. |
| FF-02 | [Apple sharing guide](https://support.apple.com/en-mide/guide/freeform/frfma5307056b/mac), manage sharing | Rolling guide, indexed full body | Board access and editing privileges are separately configurable, including individual changes and removal. |
| FF-03 | [Apple sharing guide](https://support.apple.com/en-mide/guide/freeform/frfma5307056b/mac), stop sharing | Same first-party source | Owner retains access when collaboration is stopped; participants lose the shared listing. |
| FF-04 | [Apple collaboration](https://support.apple.com/en-gb/guide/freeform/frfm4e6e2c9a6/4.0/mac/26), indexed excerpt | Explicit macOS 26, first-party | Editing a shared board depends on the owner's authorization. |
| FF-05 | [Apple scenes](https://support.apple.com/guide/freeform/navigate-and-present-scenes-frfm7cc55b64/mac), indexed excerpt; [MacStories Sequoia review](https://www.macstories.net/stories/macos-sequoia-the-macstories-review/5/), Freeform section lines 73–81 | Rolling first-party excerpt; directly inspected independent macOS 15 review | A board can contain navigable framed views; scenes can be reordered and exported/printed. |
| FF-06 | [MacStories Sequoia review](https://www.macstories.net/stories/macos-sequoia-the-macstories-review/5/), Freeform section | Independent historical report, macOS 15, not a measurement | Review describes grid snapping and canvas panning via Space plus drag. |
| FF-07 | [Apple sharing guide](https://support.apple.com/en-in/guide/freeform/frfma5307056b/mac), share a folder | Rolling indexed full section; version unconfirmed | Top-level shared folders can grant access to subsequently added contents. Do not attribute to macOS 26 until pinned. |
| J-01 | [MacStories Tahoe review](https://www.macstories.net/stories/macos-26-tahoe-the-macstories-review/5/), Journal lines 101–115; [Apple Journal guide](https://support.apple.com/en-euro/guide/journal/welcome/mac), indexed excerpt | Independent macOS 26 review and rolling first-party excerpt | Multiple journals organize distinct sets of entries; review describes cross-device iCloud sync and multimedia entries. |
| J-02 | [Apple Journal export guide](https://support.apple.com/en-lamr/guide/journal/dev883fc2329/mac), lines 58–93 | Directly inspected rolling guide; macOS 26 selector fetch failed | Print one entry or multiple entries, including date-range selection; PDF export available through print flow and dedicated multiple-entry export. |
| J-03 | [MacStories Tahoe review](https://www.macstories.net/stories/macos-26-tahoe-the-macstories-review/5/), Journal lines 114–115 | Independent qualitative observation, not measured | Toolbar translucency differs between browsing and editing according to reviewer; no numeric opacity or animation inferred. |

All regional Apple copies count as one publisher. No Apple assets copied. No runtime observation or independent reviewer commissioned in this run.

## Independent candidate design (not Apple implementation)

Freeform: separate scene ID, viewport and ordered scene collection from document geometry. Object lock is an edit guard, not authorization. A server-side permission check must precede mutation; view-only users cannot bypass it by unlocking objects. Use stable participant IDs and revocation epochs; offline edits from revoked clients require explicit conflict/rejection handling. Export takes a deliberate scene snapshot, not the currently animated viewport. Folder inheritance must be deny-by-default until version scope and revocation semantics are established.

Journal: separate journal ID, entry ID, author-selected entry date, creation timestamp, and media references. Preview and export require an explicit selection and authorization check; PDF is a separate disclosure boundary. Use timezone-aware date selection, and avoid silently including another journal. Keep exports out of logs and avoid assuming an exported PDF retains app authentication or encryption.

## Proposed fixtures (NOT executed on reference Mac)

| ID | Setup / action | Expected or question |
|---|---|---|
| FF-T1 | Lock text box; try move, rotate, copy and grouping; unlock and retry | First group denied while locked; unlocked operations available subject to permissions. |
| FF-T2 | Owner invites editor and viewer; each attempts update | Viewer denied; editor permitted. |
| FF-T3 | Revoke editor while client offline; reconnect and submit queued edits | Record actual outcome; candidate policy rejects unauthorized writes. |
| FF-T4 | Create three overlapping scenes, reorder, then export one and all | Capture page order, bounds, clipping and exact export layout; no inferred numeric tolerances. |
| FF-T5 | Add content to shared top-level folder after invitation | Record version and inherited access; verify scope first. |
| J-T1 | Create journals A/B with overlapping dates and attachments | Verify selection and organization; check search scope. |
| J-T2 | Print a single entry then a range | Capture included entry IDs and boundaries; compare PDF content and page order. |
| J-T3 | Export while locked, after unlock, and after revocation | Unknown Apple behavior; candidate policy denies unauthorized export. |
| J-T4 | Sync two devices with concurrent edits and attachment failure | Observe conflict, retry and recovery; do not infer merge algorithm. |
| J-T5 | Capture toolbar in browse/edit, light/dark and Reduce Transparency | Measure only with calibrated reference capture. |

## Search log / blockers

Queries executed: site:support.apple.com/guide/freeform Mac board scenes export PDF collaborate lock objects; site:support.apple.com/guide/journal Mac Tahoe Journal multiple journals export lock; Mac Tahoe Journal app Mac Freeform scenes independent review MacStories 2025; targeted Freeform item lock and board permissions. Opened both MacStories reviews and Apple Journal export guide. Direct opens for Apple scenes, Journal writing and protection returned HTTP 429; explicit macOS 26 Journal export selector also returned 429. No claims about Journal lock authentication or backup security from those failed pages.

Next: integrate these entries into SOURCES.json, records and derived relations after #40 is settled; check existing source URLs before adding; then investigate Freeform object hierarchy, connectors, accessibility and collaboration recovery; Journal authentication, search, deletion and backup behavior. Add version-pinned evidence and tests. Both components remain open; no L09 acceptance or L10/L11 work.

## Follow-up audit — 2026-12-01

Directly opened the exact Apple item-lock, board-sharing and Journal export URLs above; inspected lock guide lines 85–98, sharing lines 62–127 and export lines 58–93. FF-01 is supported; FF-02 individual permission changes are supported by the manage-sharing introduction; FF-07 inherited access is supported by the rolling guide's folder section but the page includes macOS 27, so reference-build availability remains unverified. J-02 is supported by the rolling export guide; the selected version is not pinned. No new runtime assertions. Other candidate rows retain earlier scope and need separate review. Regional guides are not independent.

Added `test_freeform_journal_policy.py`: six candidate unit tests cover object lock, role checks, stale authorization epochs, unknown operations, journal-specific inclusive date filtering, duplicate IDs and denied exports. These are deliberately conservative independent policies, not claims about Apple internal authorization or export sorting. CI for the new commit must be checked. Continue registry integration after PR #40; no acceptance gates closed.

## Registry integration — 2026-12-01

PR40 merged after CI 46608894200. This replacement branch starts at c9707f54b9074f0e757d8637f13590feb7cfbab5 and preserves both staged files from PR41. The ten candidates now map to component records and registry claims. Both independent review articles were directly rechecked; three Apple direct retries (lock, sharing, Journal export) returned HTTP 429, with indexed excerpts available. Do not treat the preceding direct audit as newly repeated full-text verification. All fixtures remain unexecuted on the reference Mac. Candidate tests and CI do not certify Apple behavior.
