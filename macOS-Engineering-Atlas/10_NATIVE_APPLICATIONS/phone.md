# `app.phone` — Phone

## Identity and scope / الهوية والنطاق

تطبيق الهاتف مستقل عن FaceTime؛ يستفيد من تكامل الأجهزة عند توفره.

Availability: **CURRENT_GUIDE_LISTED**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.phone`: Phone allows dialing using keypad, favorites, recent calls or contacts.

Source: [Apple](https://support.apple.com/guide/phoneapp/make-or-receive-calls-phn28c9d643a/mac), Make or receive calls. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Keypad, contacts, favorites, recents, ringing, active, ended, unavailable relay, permission states; voicemail and AI conditional.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Separate telephony provider and UI state; disclose unsupported Apple relay rather than impersonating connectivity.

## Reference fixture (unexecuted)

Mock telephony provider; exercise incoming/outgoing/cancel/end, denied permission and lost relay; no real calls.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
