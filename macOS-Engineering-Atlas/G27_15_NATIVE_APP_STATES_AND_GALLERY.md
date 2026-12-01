# G27-15 — Native app state contracts and conservative gallery resolution

## Scope and provenance

[Machine-readable state delta](21_EVIDENCE_LIBRARY/g27-native-app-state-delta.json): 12 scoped source records, 19 proposed fixtures for 13 existing component IDs, one catalog discovery candidate (Stickies), and two publisher image URLs whose binary retrieval failed. These source records are a supplemental batch, not a count of unique global sources. Exact point-build behavior and measurements remain OPEN. Prior baseline 27.2.1/26B131 is inherited, not reverified in this batch.

## Research findings

- [Apple workspace guide (27)](https://support.apple.com/guide/mac-help/desktop-menu-bar-and-dock-mchlws12345m2/27/mac/27): collapsed desktop stacks support browsing and expansion; grouping and view options are independent. Widget placement is editable; application menu ownership follows active application.
- [Settings search](https://support.apple.com/en-euro/guide/mac-help/mchl8d10839d/mac): search routes to a matched settings option, and suggestions depend on usage. Newer indexed text mentions recents, whereas the directly opened older page only describes suggestions. Preserve this discrepancy; no claim of exact stable history behavior.
- [Finder preferences (27)](https://support.apple.com/en-gb/guide/mac-help/mchlp2803/27/mac/27): configurable search scope and visible sidebar tags. [Preview (27)](https://support.apple.com/en-ie/guide/mac-help/mchlgtd_prev01/27/mac/27): Quick Look markup and PDF thumbnail reordering.
- [Notifications](https://support.apple.com/en-lamr/guide/mac-help/mchl205da693/mac): visibility gates for locked/sleeping/mirrored/shared screens. Treat policy as a backend decision, not simply visual concealment.
- [Disk Utility First Aid](https://support.apple.com/guide/disk-utility/repair-a-storage-device-dskutl1040/mac): volume/container/device order, detail and failure paths; startup volume requires appropriate recovery context. Tests use disposable images, never actual user disks.
- [Activity Monitor memory](https://support.apple.com/en-euro/guide/activity-monitor/-actmntr1004/mac): distinguish app/wired/compressed/cached memory, swap and pressure. Linux PSI/PSS semantics differ; never style a number as an Apple pressure score without a validated model.
- [Notes](https://support.apple.com/en-euro/guide/notes/not9474646a9/mac): autosave, drawing, account-specific eligibility, restrictions on locked-note duplication and independent sharing state for duplicates.

The JSON holds individual state transitions, preconditions, outcomes, source locators, suggested failure cases and null measurements. Do not promote proposed Linux behavior to observed macOS behavior.

## Missing app discovery: Stickies

[Apple Stickies guide](https://support.apple.com/en-ie/guide/stickies/stk34871/mac) and [512 Pixels gallery](https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/) both identify Stickies. Candidate app.stickies is **not yet a canonical component**; integration must update coverage catalog, queue, evidence joins and tests together. Proposed implementation separates note document data, app visibility, individual window geometry, float-on-top, translucency, collapsed state, editor formatting, metadata tooltip, import/export and delete confirmation. Never simulate always-on-top by placing normal notes above secure/authentication surfaces. Closing the app hides notes; persistent data is independent from windows. Record exact palette, title bar, size limits, animation and hover delay on reference hardware.

## Gallery resolver

[resolve_g27_gallery.py](21_EVIDENCE_LIBRARY/resolve_g27_gallery.py) is an offline, standard-library parser. It consumes a saved publisher HTML snapshot and the existing visual index, without downloading images or inventing URLs. Exact caption/alt matches only; linked images and rendered variants distinguished; ambiguity remains unresolved.

Example from atlas root (save publisher HTML using a network-enabled browser first):
```sh
python3 21_EVIDENCE_LIBRARY/resolve_g27_gallery.py gallery.html 21_EVIDENCE_LIBRARY/g27-visual-links.json > gallery-candidates.json
python3 -m unittest discover -s 25_TEST_SCENARIOS -p 'test_g27_native_apps_gallery.py'
```

This parser handles conventional HTML figure/img markup, not arbitrary JavaScript or publisher-specific layouts. A candidate is not an original-resolution image or proof of access. Review selector ambiguity, retrieve permitted URL, verify image type, visual state, dimensions, source/capture scope and digest before promoting. Do not infer original path by removing thumbnail suffixes. The publisher page direct open returned cache miss; local runtime DNS also failed. No production HTML was available for testing, so **zero gallery image URLs were resolved in this batch**. Seven synthetic tests authored; CI outcome separate.

Two exact Apple image links were extracted from the opened settings search article (link 227 and 230); retrieval failed for both. See media_candidates; do not add to verified direct-image counts. No asset files retained, no independent reviewer, no host modification.

## Next

Obtain real gallery HTML, run resolver and independently audit matching; integrate Stickies across canonical indexes; inspect native app guide inventory and add missing component candidates before changing coverage denominators. Capture and verify exact reference build and Linux host in a separate measurement session.

## G27-18 correction to the gallery evidence

The current [512 Pixels parent index](https://512pixels.net/projects/aqua-screenshot-library/) lists macOS 26 Tahoe as its newest section. The previously indexed [macOS 27 Golden Gate route](https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/) remains unverified. G27-18 now marks all 156 selector records `route_verification=UNVERIFIED`; they remain candidates for the offline resolver but are not image references. Verified binary count from that route is zero. See [G27-18 visual audit](G27_18_VISUAL_MEASUREMENT.md).
