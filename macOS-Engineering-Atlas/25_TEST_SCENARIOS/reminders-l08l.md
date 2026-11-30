# Reminders L08l reference fixtures — not run

Use synthetic lists and disposable test accounts; record app/OS build, locale, layout, device eligibility and input/output task IDs. Never publish real addresses or private tasks.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| L1 | Switch sectioned and unsectioned lists to columns | Section names become headers; Others contains unsectioned tasks |
| L2 | Attempt column view in standard Smart List and list group | Unsupported; actual disabled menu state unknown |
| L3 | Create section with selected tasks; reorder sections | Selection moves into new section; inspect order |
| L4 | Cancel deletion of populated section; then confirm on disposable list | Confirmed removal includes tasks; cancellation and undo traces to measure |
| L5 | Add items within existing category and at list bottom | Explicit placement versus automatic categorization |
| L6 | Move grocery item to None and unused suggested category | Both choices documented; classifier confidence unknown |
| L7 | Move item manually, add similar item, reset learned categories | Reset clears learned categorization; exact learning scope unknown |
| L8 | Add multilingual groceries on eligible/ineligible devices | Documented 27 capability; actual language quality unknown |
| L9 | Create family grocery list and accept invitation | Access gated on acceptance; sync delay unknown |
| L10 | Save shared, smart and grocery lists as templates with completed option | Snapshot semantics; standard grocery template; selected completed items |
| L11 | Publish synthetic template with private fields excluded | Downloadable by link; no images; inspect serialized copy |
| L12 | Stop sharing after downloading template | New downloads blocked, previous copy remains |
| L13 | Exercise listed shortcuts in two keyboard layouts | Menu mapping varies; VoiceOver focus and announcements unmeasured |

Candidate tests model projections, deletion confirmation and template field minimization only. They do not test sync, actual publishing, notification behavior, or UI parity.
