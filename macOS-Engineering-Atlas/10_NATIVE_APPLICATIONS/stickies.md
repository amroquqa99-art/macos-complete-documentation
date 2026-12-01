# `app.stickies` — Stickies

## Identity and scope / الهوية والنطاق

ملاحظات عائمة مستقلة عن تطبيق Notes، مع عنوان مختصر عند الطي.

Availability: **CURRENT_GUIDE_LISTED**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.stickies`: Sticky notes are independent desktop notes; collapsed title reflects the first line; notes can be exported to Notes.

Source: [Apple](https://support.apple.com/en-gb/guide/stickies/stk34871/mac), Create a note; collapsed title; export to Notes. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Note content, color and geometry; collapsed/expanded state; editing, floating, translucency and export; exact geometry unknown.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Use local document store and ordinary compositor-managed windows; floating notes must never cover secure surfaces.

## Reference fixture (unexecuted)

Create synthetic note, edit, collapse, expand, float, quit/relaunch, export copy; verify preservation, focus, RTL and cancellation.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
