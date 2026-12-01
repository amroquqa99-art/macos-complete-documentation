# G27-16 — Native application inventory reconciliation / استكمال حصر التطبيقات

Reference baseline inherited: 27.2.1 / 26B131. No clean-install image or actual reference hardware inspected. Guide presence does not prove bundled installation. Direct source retrieval returned cache misses/HTTP errors (AirPort notice 429); official indexed excerpts are the evidence tier, not a claim that the complete pages were read.

| App | Scope | Initial specification |
|---|---|---|
| Stickies | CURRENT_GUIDE_LISTED | [Record](10_NATIVE_APPLICATIONS/stickies.md) · [Apple](https://support.apple.com/en-gb/guide/stickies/stk34871/mac) |
| Magnifier | CURRENT_GUIDE_LISTED | [Record](10_NATIVE_APPLICATIONS/magnifier.md) · [Apple](https://support.apple.com/en-euro/guide/mac-help/mchl65554f31/27/mac/27) |
| Directory Utility | CURRENT_GUIDE_LISTED | [Record](10_NATIVE_APPLICATIONS/directory-utility.md) · [Apple](https://support.apple.com/guide/directory-utility/intro-to-directory-utility-xsvroddu001/7.0/mac/27) |
| DVD Player | CURRENT_GUIDE_LISTED | [Record](10_NATIVE_APPLICATIONS/dvd-player.md) · [Apple](https://support.apple.com/guide/dvd-player/play-a-dvd-or-dvd-movie-file-dvdp1fe13dc6/mac) |
| Phone | CURRENT_GUIDE_LISTED | [Record](10_NATIVE_APPLICATIONS/phone.md) · [Apple](https://support.apple.com/guide/phoneapp/make-or-receive-calls-phn28c9d643a/mac) |
| iMovie | OPTIONAL_APP | [Record](10_NATIVE_APPLICATIONS/imovie.md) · [Apple](https://support.apple.com/en-au/guide/mac-help/mchl110b00b7/27/mac/27) |
| GarageBand | OPTIONAL_APP | [Record](10_NATIVE_APPLICATIONS/garageband.md) · [Apple](https://support.apple.com/en-gb/guide/mac-help/mchl110b00b7/27/mac/27) |
| Pages | OPTIONAL_APP | [Record](10_NATIVE_APPLICATIONS/pages.md) · [Apple](https://support.apple.com/en-lb/guide/mac-help/mchl110b00b7/27/mac/27) |
| Numbers | OPTIONAL_APP | [Record](10_NATIVE_APPLICATIONS/numbers.md) · [Apple](https://support.apple.com/en-lb/guide/mac-help/mchl110b00b7/27/mac/27) |
| Keynote | OPTIONAL_APP | [Record](10_NATIVE_APPLICATIONS/keynote.md) · [Apple](https://support.apple.com/en-mt/guide/mac-help/mchl110b00b7/mac) |
| AirPort Utility | LEGACY_UPGRADE_RETAINED | [Record](10_NATIVE_APPLICATIONS/airport-utility.md) · [Apple](https://support.apple.com/en-us/124173) |
| Boot Camp Assistant | LEGACY_INTEL_ONLY | [Record](10_NATIVE_APPLICATIONS/boot-camp-assistant.md) · [Apple](https://support.apple.com/en-ie/guide/mac-help/mchl110b00b7/27/mac/27) |

Five current-guide entries, five optional App Store entries and two legacy profiles. AirPort Utility is discontinued, with macOS 26 last officially supported; an upgrade to 27 may retain the app. This specific compatibility notice takes precedence over the general guide listing for a clean-install baseline. Boot Camp Assistant is Intel-scoped. Phone is distinct from FaceTime; iPhone Mirroring is already indexed under ecosystem.iphone-mirroring and is not duplicated. Optional and legacy profiles are documentation targets, not required features on a clean Apple silicon reference.

## Migration and acceptance

Canonical catalog: 390; queue priorities P0 166/P1 192/P2 23/DEFER_HISTORY 9. All OPEN. Twelve initial records cite twelve scoped claims in the evidence registry, with derived relations, source routes and typed evidence. Source directory 75 entries (not unique URLs), direct editorial image links 15, named gallery selectors 156. Stickies now maps to its existing gallery label; no actual image binary resolved. 37 components direct editorial, 79 gallery-only, 274 neither; of 260 provisionally visual-required rows, 144 lack an image link. 130 nonvisual-primary rows. These totals include optional and legacy records, not an acceptance denominator for clean install.

## Remaining discovery

Inventory /System/Applications, /Applications, utilities, visible launchable system bundles and app versions on clean and upgraded reference systems. Separate bundled, optional, regional, hardware/account-dependent, downloadable and upgrade-retained records. Cross-check installed bundle IDs with guide, without reading private user files or harvesting user data. Capture each eligible UI state at native resolution and record point-build, app version, accessibility and hardware. Mark unsupported honestly. The current batch provides initial specifications and proposed fixtures, not exhaustive per-app controls, animation timings or actual observations. No independent review or D_AI runtime execution.

[Machine-readable register](21_EVIDENCE_LIBRARY/g27-native-inventory.json) · [Acceptance matrix](ACCEPTANCE_MATRIX.md)
