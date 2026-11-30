# L05 — Release-specific engineering deltas / فروق الإصدارات الهندسية

Partial batch 1: major and point releases. / دفعة جزئية أولى من الإصدارات الرئيسية والفرعية. [Structured data](feature-lineage-05.json) · [Evidence registry](../SOURCES.json).

## Evidence rules

Major release announcements identify advertised capability, not a measured build. Point-release notes identify the named release and must not be silently backdated to the initial family. A reported fix is not a verified regression test. No present-day survival, quantitative tokens, or runtime fidelity is asserted by these records.

| ID | Release | Feature | Change | Evidence |
|---|---|---|---|---|
| L05-001 | 10.6 | dock-expose | changed | `release-delta.l05-01` |
| L05-002 | 10.6 | system-app-64bit | changed | `release-delta.l05-02` |
| L05-003 | 10.6 | quicktime-x-player | changed | `release-delta.l05-03` |
| L05-004 | 10.11 | overview-single-layer | changed | `release-delta.l05-04` |
| L05-005 | 10.11 | fullscreen-pair | introduced | `release-delta.l05-05` |
| L05-006 | 10.11 | movable-resizable-search | changed | `release-delta.l05-06` |
| L05-007 | 10.13 | apfs-launch-storage-scope | introduced | `release-delta.l05-07` |
| L05-008 | 10.13 | metal2-egpu | changed | `release-delta.l05-08` |
| L05-009 | 10.14 | system-dark-mode | introduced | `release-delta.l05-09` |
| L05-010 | 10.14 | time-based-desktop | introduced | `release-delta.l05-10` |
| L05-011 | 10.14 | gallery-quick-actions | changed | `release-delta.l05-11` |
| L05-012 | 10.14 | inline-preview-edit | changed | `release-delta.l05-12` |
| L05-013 | 10.14 | capture-toolbar | introduced | `release-delta.l05-13` |
| L05-014 | 11 | menu-bar-control-center | introduced | `release-delta.l05-14` |
| L05-015 | 11 | interactive-notifications-widgets | changed | `release-delta.l05-15` |
| L05-016 | 11 | design-refresh | changed | `release-delta.l05-16` |
| L05-017 | 11.3 | airtag-support | introduced | `release-delta.l05-17` |
| L05-018 | 11.3 | ios-app-size-m1 | changed | `release-delta.l05-18` |
| L05-019 | 12 | airplay-to-mac | introduced | `release-delta.l05-19` |
| L05-020 | 12 | universal-control-announced | announced-deferred | `release-delta.l05-20` |
| L05-021 | 12.1 | shareplay | introduced | `release-delta.l05-21` |
| L05-022 | 12.3 | universal-control-beta | introduced-beta | `release-delta.l05-22` |
| L05-023 | 12.3.1 | mac-mini-second-display | fixed | `release-delta.l05-23` |
| L05-024 | 14 | desktop-interactive-widgets | changed | `release-delta.l05-24` |
| L05-025 | 14 | screensaver-wallpaper-transition | changed | `release-delta.l05-25` |
| L05-026 | 14.4.1 | external-display-usb-hub | reported-fixed | `release-delta.l05-26` |

## Reconstruction implications

- Version gates must support an exact release and optional hardware/storage/account predicates, not a single family name. Keep advertised, beta, released, reported-fixed and runtime-observed states distinct.
- Full-screen pairing, desktop tiling and overview are separate layout operations. Model restore geometry separately from window selection.
- Make application launchability and platform ABI independent of displayed file references. Separate process architecture from kernel architecture.
- UI surfaces should share settings and notification state with the appropriate service, not duplicate it in each surface. Visual changes need separately measured tokens.
- For device integration, gate on explicit supported endpoints and consent. A historical bug fix becomes a regression candidate, not a blanket compatibility promise.
- Time-varying wallpaper and login transitions require capture on a named fixture. No numerical timing is available here.

## Search ledger and remaining scope

2026-11-30: searched vendor announcements for 10.6, 10.11, 10.13, 10.14, 11, 12 and 14; opened the seven primary pages, Apple App Store version histories, and Ars coverage of 14.4.1. The US Sonoma update history (https://support.apple.com/en-us/109035) returned HTTP 429 on direct open; its indexed excerpt was not used as a new official claim. The 14.4.1 event is explicitly secondary. No runtime or independent reviewer. Next batches: Yosemite, Mountain Lion, Sierra, Catalina, additional historical point releases, developer release notes, and primary corroboration of 14.4.1. The 378-component catalog is unchanged. L05 is not exhaustive.
