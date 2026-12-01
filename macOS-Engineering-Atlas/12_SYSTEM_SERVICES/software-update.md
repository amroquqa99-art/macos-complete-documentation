# `service.software-update` — Software Update

**السلوك الموثّق / Documented behavior.** الدليل يوثّق قناة التحديث. الترقية من مرشّح تجريبي إلى مستقر عملية منفصلة. / Update flow is documented; channel switching is separate policy.

**رصد مرجعي / Reference fixture.** سجّل بناء النظام قبل/بعد التحديث دون تغيير لا داعي له. / Record the system build before and after any needed update.

**الأدلة / Evidence:** `service.update`, `release.build`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-09 — Settings contracts (partial)

- `g27-09.upgrade-entry`: General > Software Update is a documented route to the macOS 27 upgrade.

Independent Linux candidate: Expose current version, available updates, authorization, download/install/restart progress and failure separately. Linux candidate delegates to native update provider; do not mimic Apple update service or perform automatic upgrade without authorization.

[Settings and service handoff](../G27_09_SETTINGS_CONTRACTS.md). Reference-build geometry, defaults and behavior remain unmeasured.
