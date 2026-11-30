# Calendar alerts and travel — reference fixtures (not run)

Use synthetic events, disposable accounts and permissioned test locations. Record OS build, provider, route settings, notification permissions, Focus state, time zone and timestamps. Do not depend on these fixtures for critical alarms.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| O1 | Compare recognized and verbatim event location | Recognized selection adds map/weather; verbatim may lack them |
| O2 | Compare routes shorter than, equal to and longer than three hours | Over three hours excluded from departure alerts; timing unmeasured |
| O3 | Set travel duration then change location | Duration does not automatically update |
| O4 | Compare recent event location, contact address and device location | Documented origin fallback; tie-breaking unknown |
| O5 | Deny Location Services and retry | Departure alert prerequisite absent; UX unknown |
| O6 | Compare default alerts for timed, all-day and birthday events across accounts/devices | Independent category/account settings and local-only option |
| O7 | Exercise notification snooze, meeting join and directions with inert test data | Actions available when applicable; timing unknown |
| O8 | Set multiple alerts in Exchange and a supporting provider | Exchange supports one; actual editor enforcement unmeasured |
| O9 | Toggle Focus, Calendar alert settings and system notification permissions separately | Documented diagnostic checks; policy precedence unknown |
| O10 | Traverse events by Tab and change event time by keyboard | Documented navigation and 15-minute adjustment |
| O11 | Probe Linux notification server with and without actions | Candidate backend fallback; not a Mac measurement |
| O12 | Restart notification server and resume scheduler | Candidate durable alarm identity must survive; no asserted Apple oracle |

Python tests model eligibility and fallback only. No actual notification, D-Bus call, routing, scheduling or location lookup is performed. Validate with real GNOME and KDE hosts before asserting compatibility.
