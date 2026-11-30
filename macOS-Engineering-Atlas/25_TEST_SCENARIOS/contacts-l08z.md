# Contacts L08z — system integration reference fixtures (not run)

Use disposable accounts, synthetic cards and a test directory. Record OS/app build, locale, permissions, account capabilities, source identifiers and timestamps. Never use actual personal contacts.

| ID | Procedure | Documented oracle / unknown |
|---|---|---|
| Z1 | Change displayed first/last name order and sort key separately | Independent settings; collation unmeasured |
| Z2 | Configure short names, nicknames and suggestions | Mail name presentation and suggestions; exact propagation unknown |
| Z3 | Search online and offline test directory | Offline results unavailable; Exchange cap 100 |
| Z4 | Drag directory result to a writable list | Copy workflow; resulting identifiers and field mapping unknown |
| Z5 | Set My Card and sync test devices | Designation syncs; conflict policy unknown |
| Z6 | Set synthetic Related Name | Siri integration; recognition unknown |
| Z7 | Change one address format and default format | Regional formatting controls; raw-field preservation to measure |
| Z8 | Enter lunar birthdays for three supported calendar systems | Record leap-month and recurrence handling; do not infer conversion |
| Z9 | Change birthday in Contacts; inspect Calendar | Read-only derived calendar updates automatically |
| Z10 | Toggle contact permission for a test app | Per-app controls; revocation timing/cache behavior unknown |
| Z11 | Fetch unified contacts by identifier and explicit keys | Returned identifier may differ; compound predicates unsupported |
| Z12 | Navigate directory and My Card with keyboard/VoiceOver | Record focus and labels; no measured oracle |

The policy model is an independent candidate, not an implementation of Contacts, TCC, Calendar or a lunar-calendar conversion algorithm.
