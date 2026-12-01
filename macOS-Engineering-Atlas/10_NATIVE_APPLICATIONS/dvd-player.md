# `app.dvd-player` — DVD Player

## Identity and scope / الهوية والنطاق

تشغيل أقراص DVD وملفات الأفلام بصيغة DVD.

Availability: **CURRENT_GUIDE_LISTED**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.dvd-player`: DVD Player handles optical DVD media and DVD movie files.

Source: [Apple](https://support.apple.com/guide/dvd-player/play-a-dvd-or-dvd-movie-file-dvdp1fe13dc6/mac), Play a DVD or DVD movie file. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Playback, menu navigation, pause/seek, missing optical drive, unsupported media; controls and timing unmeasured.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Use authorized multimedia backend with legal codec support; no DRM circumvention.

## Reference fixture (unexecuted)

Use legal unencrypted authored test media, pause/resume, menu navigation, eject/disconnect and invalid media.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
