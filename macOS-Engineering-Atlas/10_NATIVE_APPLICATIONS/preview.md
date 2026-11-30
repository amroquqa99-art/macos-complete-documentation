# `app.preview` — Preview

**السلوك الموثّق / Documented scope.** يعرض ويحرر PDF والصور. / Views and edits PDFs and images.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** افتح نسخة PDF للاختبار وعدّلها؛ قارنها بمعاينة Quick Look غير المعدّلة. / Edit a disposable PDF and compare with an unmodified Quick Look preview.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.preview`. [سجل الأدلة / Registry](../SOURCES.json).

## L08d — PDF editing and disclosure boundaries (partial)

Research evidence: documented behavior, not runtime observation (2026-11-30).

- `preview.l08-redact`: Text redaction can be adjusted during editing and becomes permanent when the document is closed.
- `preview.l08-outline`: The macOS 27 guide says outline entries linking to redacted text are retained.
- `preview.l08-annotations`: Ordinary saving and PDF export retain editable annotations; printing to PDF flattens them.
- `preview.l08-crop`: Crop hides a portion of the PDF using a repositionable rectangular frame.
- `preview.l08-view`: The view menu supports continuous scrolling, one-page and facing-page modes, thumbnails and an outline when present.
- `preview.l08-permissions`: Opening password and owner password are distinct settings; selected permissions allow corresponding actions without the owner password. Changes apply on reopening.
- `preview.l08-sign`: Signature capture supports trackpad, built-in camera and compatible iPhone or iPad.
- `preview.l08-reader-limits`: Reader implementations need not enforce PDF permission restrictions; these restrictions alone are not a confidentiality guarantee.
- `preview.l08-force-touch`: Draw is available on Force Touch trackpads; firmer pressure produces a heavier darker line.

Independent Linux design proposal: keep crop, annotation flattening and secure redaction as distinct operations. For secure export, audit page text, outlines, metadata, attachments and incremental history; fail closed if audit is unavailable. This is a proposed safety contract, not a claim about Apple internals.

Reference fixtures (not run): use synthetic documents only. (P1) redact a unique token linked from outline, close and reopen, inspect page extraction and outline separately. (P2) save annotations normally and print to PDF, compare editability. (P3) crop and undo, inspect hidden content separately. (P4) compare foreground/background HDR with a calibrated display. (P5) switch viewing modes and record focus and page retention. Record version, hashes and actual outcomes.

Research query: site:support.apple.com/guide/preview redaction table of contents annotations flatten PDF permissions crop Preview Mac. Reviewed indexed guide sections; no independent source or runtime verification. Additional queries: Preview password protection, signature capture, qpdf 11.5 encryption restrictions. Direct macOS 27 annotation guide verified; crop and signature direct URLs returned 429, so crop uses the annotation guide and signature uses indexed Apple text. The earlier HDR and crop-recovery claims remain research candidates pending narrower verification. Independent qpdf documentation cross-checks the permission boundary, not Preview behavior. Remaining: HDR, crop recovery, signatures lifecycle, accessibility and runtime capture. See [PDF fixtures](../25_TEST_SCENARIOS/preview-l08.md).
