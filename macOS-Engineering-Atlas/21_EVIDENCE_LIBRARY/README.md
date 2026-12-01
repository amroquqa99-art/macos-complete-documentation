# مكتبة الأدلة / Evidence library

- [Claim registry / سجل الادعاءات](../SOURCES.json)
- [Vendored media provenance / مصادر الوسائط المحلية](../../docs/assets/SOURCES.md) and [machine-readable manifest / البيان الآلي](../../docs/assets/SOURCES.json)
- [Local visual gallery and video posters / معرض الصور وملصقات الفيديو](../../docs/media/README.md)

فحص بصمة ملف يثبت هويته قياساً إلى البيان. التحقق من موضعه في مصدر Apple يدعم نسبته؛ لا يثبت ظروف الالتقاط أو صحة كل تعليق تاريخي. مثال: ملف Mac OS 9 يشير اسمه إلى 9.0.4، والتعليق يشير إلى 9.2.2، لذلك النسخة الفرعية `CONFLICTING`.

The digest establishes byte identity against the manifest. Source placement supports attribution. Capture conditions and historical captions require separate evidence. For Mac OS 9, the filename indicates 9.0.4 and the caption 9.2.2; the point release is `CONFLICTING`.

## Golden Gate external federation

[Research overview](G27_SOURCE_FEDERATION.md) · [Source directory](g27-source-directory.json) · [Visual links](g27-visual-links.json) · [All component evidence routes](g27-component-evidence.json). External image references are links only, separate from vendored media; no claim of native calibration.

## G27-14 typed evidence

[Typed evidence graph](g27-typed-evidence.json) · [Interaction and research integration](../G27_14_TYPED_EVIDENCE_AND_INTERACTION.md). Counts in G27-13 are a historical snapshot; current counts in g27-component-evidence.json and g27-typed-evidence.json. Provisional evidence classes overlap; nonvisual architecture does not require a screenshot.

## G27-15 supplemental state evidence

[Native app state delta](g27-native-app-state-delta.json) · [Conservative gallery resolver](resolve_g27_gallery.py) · [Research handoff](../G27_15_NATIVE_APP_STATES_AND_GALLERY.md). No new verified image binaries; candidates kept separate.

## G27-16 native inventory

[Scoped native app inventory](g27-native-inventory.json) and [inventory reconciliation](../G27_16_NATIVE_INVENTORY.md). Current totals are computed from the catalog and graph, not earlier checkpoint snapshots. Stickies gallery label linked, no resolved image binary.

## G27-18 visual source audit

[Visual source audit and exact image links](../G27_18_VISUAL_MEASUREMENT.md) · [reference asset registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). The old 156 gallery selectors now carry `route_verification=UNVERIFIED`; they are not images. Current parent archive index shows macOS 26 as newest. Use the typed graph's `visual_evidence_status` as the current override; the older `visual_requirement` field is provisional.

## G27-19 window chrome

[Window chrome and Liquid Glass specification](../G27_19_WINDOW_GLASS_CHROME.md) · [machine-readable contract](../23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json). Fifteen official claims link 28 component records. Forty-four fixtures remain unexecuted. No pixel dimensions or timing values are inferred from API semantics.

## G27-20 menu bar

[Menu bar and app menu behavior](../G27_20_MENU_BAR_MENUS.md) · [machine-readable contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json). Includes 13 official claims, 15 component cross-references and 44 proposed fixtures. Menu icon visibility default is automatic, not assumed hidden.

## G27-21 system surfaces

[Dock, Control Center, Notification Center, Spotlight and Siri AI](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md) · [machine-readable system overlay contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json). 26 source routes, 23 claims and 27 component records; 67 proposed fixtures, no native captures. Arabic and 27.3+ Live Activities are explicitly capability/version gated.

## G27-22 Continuity and iCloud

[Detailed feature and compatibility specification](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable claims, image links and 84 fixtures](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json). Added 29 source routes and 51 claims. Sixteen image links are individually release-scoped; none is a calibrated 26B131 capture. Distinguish indexed Apple pages from pages opened in full, and do not turn a qualitative AirDrop speed report into a benchmark.
