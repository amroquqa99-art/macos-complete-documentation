# `app.numbers` — Numbers

## Identity and scope / الهوية والنطاق

الجداول والصيغ والمخططات.

Availability: **OPTIONAL_APP**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.numbers`: Numbers supports spreadsheets, formulas and interactive charts; it can be installed if absent.

Source: [Apple](https://support.apple.com/en-lb/guide/mac-help/mchl110b00b7/27/mac/27), Numbers entry. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Proposed discovery: sheets, tables, formulas, chart inspector, calculation errors.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Independent spreadsheet implementation; don't assume formula compatibility.

## Reference fixture (unexecuted)

Use synthetic workbook; validate recalculation, undo, chart data and export.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
