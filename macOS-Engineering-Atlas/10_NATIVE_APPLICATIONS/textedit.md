# `app.textedit` — TextEdit

**السلوك الموثّق / Documented scope.** يحرر النص العادي والمنسق وHTML. / Edits plain text, rich text and HTML.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** أنشئ نصًا منسقًا وقارن نسخة نص عادي دون الكتابة فوق الأصل. / Compare rich and plain output using separate files.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.textedit`, `app.feature.writing-tools-scope`, `app.feature.writing-tools-tone`. [سجل الأدلة / Registry](../SOURCES.json).

## L08g — Document modes, encoding and recovery (partial)

- `textedit.l08g-format`: Changing a styled document to plain text discards formatting and saves as TXT; rich mode supports tables and images and uses RTF.
- `textedit.l08g-types`: New documents default to rich text; save formats include Word, OpenDocument, Web Archive, HTML, rich text and plain text.
- `textedit.l08g-defaults`: New-document preferences include document format, window size, separate font choices and rich-document author properties.
- `textedit.l08g-substitution`: Smart punctuation and spelling correction can be limited to rich text or enabled for rich, plain and HTML documents.
- `textedit.l08g-encoding-pref`: Opening and saving plain text have independently configurable default encodings; a setting adds TXT extensions.
- `textedit.l08g-html-mode`: HTML can be edited as source or formatted content; the open-dialog option to ignore rich-text commands selects source mode, and a persistent preference is available.
- `textedit.l08g-html-punctuation`: The guide distinguishes default curly punctuation substitutions in formatted HTML from straight punctuation in code editing.
- `textedit.l08g-html-save`: HTML output settings select document type, CSS style, character encoding and optional whitespace preservation.
- `textedit.l08g-wrap`: Wrapping can follow window width or paper margins; paper size is set through Page Setup.
- `textedit.l08g-print`: Disabling print rewrapping preserves editor line breaks; the guide says printed document margins cannot be adjusted in TextEdit.
- `textedit.l08g-hyphen`: Automatic line-end hyphenation can be toggled in the Format menu.
- `textedit.l08g-recover`: Recovery paths include document-version restoration, undo, or rich-mode conversion followed by manual formatting.
- `textedit.l08g-auto-encoding`: The documented default is automatic encoding selection for display; the detection algorithm is not specified.
- `textedit.l08g-restore-copy`: The general macOS document-version interface offers restoring a separate copy using Option; TextEdit-specific availability needs reference verification.
- `textedit.l08g-strict-codec`: Python codecs support strict error handling that raises UnicodeError rather than silently substituting data.

Independent Linux proposal: separate document format, presentation mode, encoding and dirty state. HTML source editing must not apply rich-text punctuation transforms. Require confirmation for destructive format conversion, preserve the original until an atomic write succeeds, and reject undecodable/unencodable data rather than silently replacing characters. Use strict codecs as a candidate backend; rendering untrusted HTML must not execute active content or fetch external resources without consent. Wrap is a presentation choice, not a mutation of stored line endings. Preserve separate snapshots for recovery; autosave intervals, conflict semantics and actual version integration remain unknown. See [reference fixtures](../25_TEST_SCENARIOS/textedit-l08g.md).

Research 2026-11-30: queries site:support.apple.com/guide/textedit settings plain rich HTML encoding, convert and restore, substitutions and wrap; mac-help document versions; Python codecs strict errors. Read indexed full guide sections for create, preferences, HTML and wrap; three direct opens (create, encoding and versions) returned HTTP 429. Encoding and general restore-copy claims limited to visible indexed excerpts. Python documentation corroborates candidate codec behavior, not TextEdit internals. No independent TextEdit behavioral source or runtime measurement. Next: text system, tables, attachments, RTL, shortcuts, accessibility and autosave conflicts; then other apps.

## L08h — Paragraph layout, writing direction and attachments (partial)

- `textedit.l08h-tabs`: Ruler tab positions support left, center, right and decimal alignment; users can drag to reposition or remove them.
- `textedit.l08h-cell-tabs`: Adding tab stops within table cells is unsupported.
- `textedit.l08h-ruler`: Ruler settings can be copied between documents.
- `textedit.l08h-direction`: The Writing Direction command supports mixed RTL and LTR text.
- `textedit.l08h-vertical`: Users can switch between horizontal and vertical layout for applicable languages.
- `textedit.l08h-symbols`: The Emoji & Symbols command opens character selection at the insertion point.
- `textedit.l08h-kern`: Tightening and loosening can be repeated; default and none are distinct choices.
- `textedit.l08h-line`: Expanded controls distinguish line height multiple, line height, inter-line and paragraph spacing.
- `textedit.l08h-break`: Paragraph spacing controls adjust spacing around paragraph breaks.
- `textedit.l08h-attachment`: Photos, movies and files can be dragged from Finder into the document.
- `textedit.l08h-tables`: The table dialog provides row and column counts, alignment and cell color controls.
- `textedit.l08h-fonts`: Font typography options include ligatures, glyph variants and numeric spacing.
- `textedit.l08h-joiners`: Unicode specifies shaping effects of joiners relative to logical neighbors even when display order rearranges them.

Independent Linux design: separate logical Unicode text, paragraph direction, layout orientation and metrics. Preserve joiners; use conformant bidi and shaping backends, not reversed strings. Tab stops are paragraph metadata; reject adding stops inside table cells in the candidate compatibility model. Treat attachments as untrusted data, never implicitly execute them. See [fixtures](../25_TEST_SCENARIOS/textedit-l08h.md).

Research 2026-11-30: queries site:support.apple.com/guide/textedit paragraph alignment tab stops table cells copy ruler; writing direction vertical layout; line height spacing; attachments; Unicode UAX9 logical neighbors. Six direct Apple opens returned HTTP 429; indexed sections for ruler, characters and spacing read, other claims restricted to visible excerpts. Regional copies not independent. UAX9 is normative candidate-backend evidence only. Attachment extraction, detailed table editing, autosave conflicts, accessibility and caret behavior remain open. No Mac observations. Next: expand native app coverage.
