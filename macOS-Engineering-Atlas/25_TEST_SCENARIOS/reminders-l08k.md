# Reminders L08k — reference fixtures (not run)

Use synthetic tasks, disposable lists and authorized test devices. Record OS/app builds, time zone, locale, account capabilities, permission settings and notification timestamps. Do not rely on test reminders for medication or emergencies.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| K1 | Create date-only and timed reminders | Distinct scheduling modes; actual delivery time unmeasured |
| K2 | Configure early reminder and urgent alarm | Advance alert; urgent delivery on eligible Find My location device |
| K3 | Configure hourly, weekly and ordinal monthly repetition | Rule choices available; DST and invalid calendar dates unmeasured |
| K4 | Set repeat end date; complete last occurrence | End rule supported; next-instance generation unknown |
| K5 | Snooze nonrepeating reminder | Notification recurrence distinct from task recurrence |
| K6 | Change all-day notification time and overdue setting | Preferences apply; overdue begins following day when enabled |
| K7 | Configure location radius and arriving/leaving; deny location permission | Supported controls; record denied-state UX |
| K8 | Combine time and arrival, vary order | First trigger alerts; duplicate delivery and race behavior unknown |
| K9 | Indent/outdent in regular list; attempt in Smart List | Regular nesting supported; Smart List creation restricted |
| K10 | Complete, delete or move disposable parent | Descendants affected; atomicity and restoration unknown |
| K11 | Convert regular list with subtasks to Smart List | Default-list move and tag, nesting lost |
| K12 | Attempt converting default/shared list | Conversion restricted |
| K13 | Match included/excluded tags under all/any mode | Compare actual task IDs and legacy-device behavior |
| K14 | Assign, reassign and unassign on shared list | Participant choices and notifications; delivery timing unknown |
| K15 | View scheduled repeating task in Calendar and try completing future occurrence | Future occurrence disabled until current completed |
| K16 | Change time zone, cross DST and reconnect after missed occurrences | Record observed behavior; no assumed oracle |

Candidate policy tests model hierarchy and occurrence gating; no scheduler, location service, notification system or sync implementation. A passing model does not establish Apple runtime equivalence.
