# `app.migration-assistant` — Migration Assistant

**السلوك الموثّق / Documented scope.** ينقل معلومات من جهاز أو نسخة Time Machine أو قرص. / Transfers information from a computer, backup or disk.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** افحص اكتشاف مصدر مؤقت على جهاز اختبار دون بدء النقل. / Check source discovery without starting a migration.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.migration-assistant`. [سجل الأدلة / Registry](../SOURCES.json).

## L08aj — Operational contracts (partial)

- `migration-assistant.l08aj-scope`: Mac-to-Mac migration copies selected user information without erasing the source or replacing the receiving operating system; a Time Machine backup is also a supported source.
- `migration-assistant.l08aj-entry`: Migration is available during first-run setup and as a standalone utility after setup, with administrative authorization when requested.
- `migration-assistant.l08aj-pairing`: After source selection, a displayed security code, if present, must agree on both machines.
- `migration-assistant.l08aj-selection`: The utility calculates data size before presenting selectable categories and expandable item selection.
- `migration-assistant.l08aj-credential`: Migrated administrator accounts require a chosen password; standard accounts receive a temporary password changed on first login.
- `migration-assistant.l08aj-collision`: A same-name account collision offers replacement (sometimes with preservation of old data) or renaming the incoming account to retain both.
- `migration-assistant.l08aj-authorization`: The destination may require authentication by an already authorized local user before the transfer completes.
- `migration-assistant.l08aj-mail`: Transferred mail may still require account setup before it can be accessed.

### Independent Linux translation

Represent discovery, optional pairing challenge, storage preflight, category selection, per-account collision resolution, authorization, copy, verification and activation as separate stages. Bind approvals to the source/destination identities and exact plan. Do not log passwords, store temporary credentials in plain text, silently replace destination accounts or delete source files. Stage and verify copies before activation, and report interrupted transfers as incomplete. Preserve stable destination account identities and map permissions deliberately; never copy platform-specific authorization records as if they were portable.

[Reference fixtures](../25_TEST_SCENARIOS/l08aj-backup-migration.md). Remaining gaps: Windows source scope, app compatibility, network transport, interrupted copy behavior, credential lifetime, account identifiers and ownership, exact capacity preflight, logs, accessibility and reference measurements. No empirical reference-build results.
