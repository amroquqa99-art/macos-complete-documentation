# `fs.conflicts` — Conflicts

**السلوك الموثّق / Documented behavior.** عند وجود تعارض يقرّر النظام بين الاحتفاظ بكليهما أو الاستبدال؛ لا تكتفِ بلون التنويه. / Conflicts offer keep-both or replace; highlight color is not the decision.

**رصد مرجعي / Reference fixture.** باستخدام ملفات اختبار متطابقة الأسماء، سجّل خيارات الحوار والاسم الناتج. / With same-named test files, record dialog options and the resulting name.

**الأدلة / Evidence:** `fs.filemanager`, `fs.tags`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.gio-backup`: A requested backup can fail separately; invalid names and non-regular targets have distinct errors. The candidate must not silently retry without backup.
- `g27-08.gio-etag`: GIO replace supports an expected ETag and may reject stale content; local safe replacement may use a temporary file and rename, but atomicity is not universal.

Independent Linux candidate: Bind explicit replacement approval to destination identity/revision. Recheck before commit; changed destination or failed backup requires a new decision. No implicit recursive merge, atomicity, or undo guarantee.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.
