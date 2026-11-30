# `app.preview` — Preview

**السلوك الموثّق / Documented scope.** يعرض ويحرر PDF والصور. / Views and edits PDFs and images.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** افتح نسخة PDF للاختبار وعدّلها؛ قارنها بمعاينة Quick Look غير المعدّلة. / Edit a disposable PDF and compare with an unmodified Quick Look preview.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.preview`. [سجل الأدلة / Registry](../SOURCES.json).

## L08d — PDF editing and disclosure boundaries (partial)

Research evidence (official documentation, not runtime observation; accessed 2026-11-30):

- [Preview 27 annotation guide](https://support.apple.com/en-gb/guide/preview/prvw11580/11.0/mac/27), Redaction Selection: redaction becomes permanent on closing; linked outline entries survive. The [26 guide](https://support.apple.com/en-gb/guide/preview/prvw11580/11.0/mac/26) documents permanence but does not establish the outline behavior. Absence of that note is not proof of a version change.
- Same guides, save note: normal save/export preserves editable annotations; print-to-PDF flattens annotations. Flattening is not a confidentiality guarantee.
- [Crop and rotation guide](https://support.apple.com/en-mt/guide/preview/prvw11567/mac), Crop a PDF: rectangular selection defines visible area; immediate undo and prior-version recovery are documented. Do not equate crop with destruction of underlying content.
- [Viewing guide](https://support.apple.com/en-mide/guide/preview/prvw11470/mac), View PDFs or images: continuous, single-page and two-page viewing; HDR from macOS 15, with foreground restriction in the documented comparison scenario. Exact build and HDR hardware behavior unmeasured.

Independent Linux design proposal: keep crop, annotation flattening and secure redaction as distinct operations. For secure export, audit page text, outlines, metadata, attachments and incremental history; fail closed if audit is unavailable. This is a proposed safety contract, not a claim about Apple internals.

Reference fixtures (not run): use synthetic documents only. (P1) redact a unique token linked from outline, close and reopen, inspect page extraction and outline separately. (P2) save annotations normally and print to PDF, compare editability. (P3) crop and undo, inspect hidden content separately. (P4) compare foreground/background HDR with a calibrated display. (P5) switch viewing modes and record focus and page retention. Record version, hashes and actual outcomes.

Research query: site:support.apple.com/guide/preview redaction table of contents annotations flatten PDF permissions crop Preview Mac. Reviewed indexed guide sections; no independent source or runtime verification. Remaining: permissions, signatures, accessibility, registry integration and automated tests.
