# L08e reference fixtures — not run

Use synthetic PDF copies with uniquely labelled pages, annotations, outlines and form fields; record build, input/output SHA-256, source modification timestamps and selection state.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| E1 | Insert blank and file page after B in A,B,C | New page follows B; selection afterwards unknown |
| E2 | Delete annotated B | B and its annotations removed; undo scope unknown |
| E3 | Drag nonadjacent thumbnails to destination gap | Selection and insertion supported; relative order and source persistence to measure |
| E4 | Duplicate document then combine another PDF | Edits autosaved; verify original hash and destination order |
| E5 | Drag thumbnail onto desktop | New PDF created; metadata inheritance unknown |
| E6 | Fill interactive form and noninteractive form | Field entry or text-box fallback; tab traversal unknown |
| E7 | Use synthetic Contacts card in supported form | AutoFill populates matching details; inspect confirmation and fields |
| E8 | Create dummy signature description, navigate with VoiceOver | Description spoken; precise focus and wording unknown |
| E9 | Delete dummy saved signature with two authorized Macs | Local Markup and synchronized library removal; timing and embedded copies unknown |
| E10 | Crop then undo; close and recover previous version | Recovery paths documented; record actual availability |
| E11 | Rotate selected pages left and right with Option | Selection-specific rotation; save/reopen check |
| E12 | Merge sample forms/outlines with qpdf 11.8 | Linux backend test only; audit document-level structures and page labels |

Never capture actual signatures or private contact records. The accompanying Python model tests page order and atomic rejection only; no PDF parsing or actual macOS observation.
