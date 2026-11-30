# Calendar time semantics — reference fixtures (not run)

Use synthetic calendars, disposable accounts and authorized invitees only. Record OS/app build, locale, system/display/event time zones, tzdata version and exported files.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| M1 | Enable zone support; change display zone | Existing zoned events shift display placement |
| M2 | Create in alternate zone; switch back | Event retains created zone |
| M3 | Set event Floating; change display zone | Wall-clock placement unchanged |
| M4 | Create all-day and timed multiday events | Both supported; inspect export |
| M5 | Configure custom repeating event | Custom rule supported; generated dates unknown |
| M6 | Delete a single occurrence | Other instances remain; inspect serialization |
| M7 | Delete occurrence and future events | Earlier instances remain; provider support unknown |
| M8 | Move one occurrence to another day | Compare original recurrence identity in ICS against RFC |
| M9 | Repeat across leap day and DST gap | Compare RFC requirements separately from observed Calendar behavior |
| M10 | Enter two synthetic invitees | Suggestions depend on prior interactions; ranking unknown |
| M11 | Compare availability on supporting and unsupported service | Availability control gated on service capability |
| M12 | Propose alternative time on supporting service | Inspect organizer response with consent |
| M13 | Export all disposable calendars | ICBU archive offered; restore and overwrites unmeasured |
| M14 | Navigate time-zone menu and event editor with VoiceOver | Record focus and labels; no asserted oracle |

The accompanying Python tests are independent candidate rules for date intervals and recurrence identity. They do not implement a calendar engine, invitations, archive parsing or macOS behavior. RFC 5545 is an interchange reference, not evidence of Apple internal implementation.
