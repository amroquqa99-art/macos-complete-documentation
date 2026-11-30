# TextEdit format and encoding fixtures — not run

Use copies of synthetic multilingual documents containing Arabic, combining marks, emoji, tables and image attachments. Record OS/app build, preferences, input layout and hashes.

| ID | Procedure | Documented oracle / open measurement |
|---|---|---|
| T1 | Convert formatted RTF to plain then rich | Formatting lost; restoration requires undo/version/manual formatting |
| T2 | Change default document mode and fonts; open existing document | New-document preferences; existing-document effects unknown |
| T3 | Open HTML formatted and as source | Distinct modes; compare visible text and raw bytes |
| T4 | Type straight quotes and double hyphens in both modes | Source mode default uses straight punctuation; preference precedence unmeasured |
| T5 | Save HTML with whitespace setting toggled | Compare emitted HTML and rendered blank areas |
| T6 | Open mixed Arabic/Latin UTF-8 and legacy encoded text | Automatic encoding default; detection accuracy unknown |
| T7 | Set different read/write encodings; save unsupported glyphs | Record actual prompt, loss handling and output bytes |
| T8 | Toggle TXT extension preference | Inspect output filename and extension conflict handling |
| T9 | Switch wrapping from window to page; change paper size | Layout changes; compare document bytes |
| T10 | Print with rewrapping disabled; toggle hyphenation | Record line breaks and page count |
| T11 | Restore previous version after destructive conversion | Recovery documented; inspect availability, data loss and original hashes |
| T12 | Attempt general macOS Restore a Copy in TextEdit | App-specific support unknown; do not assume success |
| T13 | Abrupt termination and concurrent edit on disposable copy | Autosave cadence, conflict and recovery behavior unknown |
| T14 | Navigate rich/plain RTL and mixed text using VoiceOver | Focus, direction, selection and spoken labels unknown |

Independent policy tests use real Python encoders but no RTF/HTML parser or actual file writes. They reject unconfirmed lossy conversions and strict encoding failures. Atomic storage and crash recovery need additional backend tests.
