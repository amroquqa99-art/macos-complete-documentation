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

Reference fixtures (not run): P1–P9 are defined in [preview-l08.md](../25_TEST_SCENARIOS/preview-l08.md). Record version, hashes and actual outcomes.

Research query: site:support.apple.com/guide/preview redaction table of contents annotations flatten PDF permissions crop Preview Mac. Reviewed indexed guide sections; no independent source or runtime verification. Additional queries: Preview password protection, signature capture, qpdf 11.5 encryption restrictions. Direct macOS 27 annotation guide verified; crop and signature direct URLs returned 429, so crop uses the annotation guide and signature uses indexed Apple text. The earlier HDR and crop-recovery claims remain research candidates pending narrower verification. Independent qpdf documentation cross-checks the permission boundary, not Preview behavior. Remaining: HDR, crop recovery, signatures lifecycle, accessibility and runtime capture. See [PDF fixtures](../25_TEST_SCENARIOS/preview-l08.md).

## L08e — Page transactions, forms and signature lifecycle (partial)

- `preview.l08e-insert`: Insertion of blank or imported pages follows the selected page.
- `preview.l08e-delete`: Removing selected pages also removes their annotations.
- `preview.l08e-extract`: Dragging page thumbnails between documents transfers pages; dragging to the desktop can create a separate PDF.
- `preview.l08e-combine`: Nonadjacent thumbnails can be selected with Command; pages can be inserted between existing pages.
- `preview.l08e-autosave`: Edits are autosaved; duplicate source documents first when originals must remain intact.
- `preview.l08e-form`: If direct field entry is unavailable, a text box can be added instead.
- `preview.l08e-autofill`: Supported PDFs offer contact-based AutoFill with a choice of another contact.
- `preview.l08e-sign-access`: A signature can have a user-defined description announced by VoiceOver in the selection list.
- `preview.l08e-sign-delete`: Deleting a stored signature removes it from local Markup apps and other Macs using iCloud Drive.
- `preview.l08e-crop-undo`: Immediate undo and recovery using an earlier saved version are documented.
- `preview.l08e-rotate`: Rotation can apply to selected pages; Option switches the toolbar direction to right.
- `preview.l08e-qpdf-limit`: qpdf 11.8 has incomplete page-related document-level handling; outlines, forms and tags are copied from the primary input.

Independent design: identify pages independently of visible page number. Make insertion/deletion/reorder atomic in the model and preserve originals by explicit duplicate/export. Reconcile outlines, form fields, tags and page labels separately before export; do not treat qpdf page selection as full fidelity. A stored signature is a sensitive reusable asset, not a certificate-backed digital signature; use explicit consent and keep synchronized deletion separate from already embedded document appearances, whose behavior remains unmeasured. See [reference fixtures](../25_TEST_SCENARIOS/preview-l08e.md).

Research 2026-11-30: queries Apple Preview add delete move pages, combine PDFs, delete signature, crop undo; qpdf page selection limitations. Read full indexed page guide, opened combine (27), forms and crop guides and qpdf 11.8 limitations. Regional copies are not independent; qpdf is evidence only for implementation constraints. No reference runtime. Image editing, HDR, keyboard focus and actual sync/rollback remain open.
