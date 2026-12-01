# `service.network-configuration` — Network Configuration

**السلوك الموثّق / Documented behavior.** Wi-Fi settings تعرض التفاصيل وDNS وTCP/IP والتحكم في العناوين الخاصة. / Wi-Fi settings expose TCP/IP and DNS and private-address choices.

**رصد مرجعي / Reference fixture.** بدّل عنوان Wi-Fi خاصًا بين off/fixed/rotating وسجّل العرض. / Cycle private Wi-Fi address settings and record displayed address behavior.

**الأدلة / Evidence:** `service.wifi`, `service.nete`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-09 — Settings contracts (partial)

- `g27-09.nm-checkpoint`: NetworkManager supports per-device checkpoints with optional timed rollback; explicit rollback returns device-specific outcomes.
- `g27-09.nm-permissions`: NetworkManager distinguishes allowed, authentication-required and denied permissions, signals authorization changes, and reports software versus hardware wireless enablement separately.

Independent Linux candidate: Separate wireless hardware kill, software enablement, connection profile, active connection, connectivity and permission. Use scoped NetworkManager checkpoints when supported, positive rollback timeout and device-specific result checks. Never destroy other clients' checkpoints or assume rollback succeeds.

[Settings and service handoff](../G27_09_SETTINGS_CONTRACTS.md). Reference-build geometry, defaults and behavior remain unmeasured.
