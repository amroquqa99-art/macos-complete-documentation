# `app.directory-utility` — Directory Utility

## Identity and scope / الهوية والنطاق

إدارة خدمات الدليل ومصادر المصادقة وجهات الاتصال.

Availability: **CURRENT_GUIDE_LISTED**. Guide/compatibility evidence only; actual install, app build, 27.2.1 runtime, hardware eligibility and geometry unverified.

- `g27-16.directory-utility`: Directory service configuration changes the related authentication and contacts entries; Active Directory connectivity is supported.

Source: [Apple](https://support.apple.com/guide/directory-utility/intro-to-directory-utility-xsvroddu001/7.0/mac/27), Services, Authentication, Contacts. Indexed text checked 2026-12-01; direct fetch not established. [Evidence registry](../SOURCES.json).

## Surface and state discovery / الحالات

Service list, edit, locked/authorized state, authentication/contact search policies, unavailable server; exact dialogs unknown.

This is a discovery/implementation checklist. It does not establish exact controls, colors, dimensions, motion, sounds, default shortcuts or undocumented behavior. Capture light/dark, focused/inactive, keyboard, pointer, RTL, accessibility and relevant failure states on the applicable device.

## Independent implementation proposal / Linux

Use vetted SSSD/realmd or equivalent adapter; don't modify live authentication; retain local recovery access.

## Reference fixture (unexecuted)

Use isolated mock directory; read config, stage changes, deny authorization, simulate unreachable service and rollback.

Record actual build, app version, hardware, permissions, capture metadata and observed outcome. Unknown values remain null. Acceptance OPEN; no claim of measured parity.
