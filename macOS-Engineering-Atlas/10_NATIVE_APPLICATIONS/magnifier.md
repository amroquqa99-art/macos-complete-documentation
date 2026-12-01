# `app.magnifier` — Magnifier

## Identity and scope / الهوية والنطاق

تكبير البيئة المحيطة باستخدام كاميرا وليس تكبير سطح المكتب فقط.

Availability: **CURRENT_GUIDE_LISTED**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.magnifier`: Magnifier uses a camera to enlarge surroundings, can capture an image, and has conditional AI assistance.

Source: [Apple](https://support.apple.com/en-euro/guide/mac-help/mchl65554f31/27/mac/27), Camera connection; capture image; Ask Magnifier. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Camera selection, live image, magnification, captured image sidebar, permission denied, disconnected and AI unavailable states.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Use authorized PipeWire/portal or supported camera stack; separate zoom and capture from optional AI.

## Reference fixture (unexecuted)

Use synthetic camera test pattern, permission denial, zoom, capture and disconnect; verify focus and no background capture.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
