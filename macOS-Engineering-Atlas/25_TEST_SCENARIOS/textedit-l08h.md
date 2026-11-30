# TextEdit layout fixtures — not run

Use synthetic Arabic/English and Japanese documents; record OS/app build, locale, fonts, accessibility settings and before/after hashes.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| H1 | Add each ruler tab type, drag and remove | Four alignment choices; pixel positions unmeasured |
| H2 | Attempt adding a ruler stop in a table cell | Unsupported; exact disabled state unknown |
| H3 | Copy ruler between documents | Settings transferred; selection scope unknown |
| H4 | Mix Arabic and English with joiners, change writing direction | Direction controls available; caret/selection traces unknown |
| H5 | Toggle vertical and horizontal layout with Japanese sample | Supported switch; layout geometry unknown |
| H6 | Insert symbols via Character Viewer | Selection inserted; focus restoration unknown |
| H7 | Repeatedly tighten/loosen and reset character spacing | Commands available; metric increments unknown |
| H8 | Change line height, inter-line and paragraph spacing independently | Controls distinct; actual geometry unknown |
| H9 | Drop synthetic photo, movie and inert file | Insertion supported; serialization and extraction unknown |
| H10 | Change table rows/columns, alignment and cell color | Controls available; content retention unknown |
| H11 | Toggle available ligatures and number spacing | Compare glyphs with same text; font-dependent |
| H12 | Keyboard and VoiceOver navigation across mixed-script table | No asserted oracle; collect focus and announcements |

The model tests only preserve logical text and enforce candidate tab-stop constraints. They do not implement bidi shaping, RTF, attachment handling or macOS rendering.
