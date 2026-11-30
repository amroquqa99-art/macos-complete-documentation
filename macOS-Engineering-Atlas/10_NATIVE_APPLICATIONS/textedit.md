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
