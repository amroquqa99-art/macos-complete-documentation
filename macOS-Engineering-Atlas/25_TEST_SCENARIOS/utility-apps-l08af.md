# L08af — Calculator, Clock and Weather reference fixtures (not run)

Use synthetic inputs, isolated settings and mock weather feeds. Record OS/app builds, locale, input sequence, settings, reference timestamps and observed UI states. No real weather emergencies or personal locations are required.

| ID | Application | Procedure | Documented expectation / unknown |
|---|---|---|---|
| AF1 | Calculator | Enter digits, use Delete, C and AC | Distinct clear scopes |
| AF2 | Calculator | Evaluate 1 × 2, press equals repeatedly | Repeat prior operation |
| AF3 | Calculator | Set zero displayed decimal places, divide 99 by 10, restore precision | Display rounds; stored value preserved |
| AF4 | Calculator | Compare precedence, parentheses and radians/degrees | Standard precedence and separate angle mode |
| AF5 | Calculator | Exercise memory add/subtract/recall/clear | Distinct memory state |
| AF6 | Calculator | Divide 99 by 10 in programmer mode; edit a bit | Positive fractional result truncated; width/signedness unmeasured |
| AF7 | Calculator | Switch RPN on/off and exercise stack operations | Enter, exchange, roll and drop |
| AF8 | Calculator | Convert in either field, swap; disable network for currency | Bidirectional units; current currency rate needs network |
| AF9 | Calculator | Open, copy and delete a previous calculation | History actions; persistence unmeasured |
| AF10 | Calculator | Open Math Notes | Notes integration; exact parser unmeasured |
| AF11 | Clock | Add, reorder and delete world clocks; change widget city | Location-specific display and independent widget |
| AF12 | Clock | Set recurring alarm and snooze duration | Configurable recurrence, sound and snooze |
| AF13 | Clock | Stop alarm, disable and reenable | Dismissal and enabled state distinct |
| AF14 | Clock | Start stopwatch, lap, sleep, stop and resume | Elapsed timing continues across sleep; face change independent |
| AF15 | Clock | Start two timers, pause one and sleep | Independent countdowns; active timer continues |
| AF16 | Clock | Use Stop Playing on disposable media | Media end action; actual delivery and scope unmeasured |
| AF17 | Clock | Repeat or stop from timer notification | Notification actions; races unmeasured |
| AF18 | Clock | Exercise a DST gap/fold with test clock | Reference behavior unknown; capture, don't assume |
| AF19 | Weather | Compare hourly and ten-day forecast cards | Forecast ranges and current conditions |
| AF20 | Weather | Toggle map overlays, range and location pins | Conditional layer and range availability |
| AF21 | Weather | Deny location permission and select a saved city | No inferred permission to use precise location |
| AF22 | Weather | Reorder saved cities and inspect menu bar | First listed location determines menu-bar weather |
| AF23 | Weather | Toggle OS notification permission and per-location severe/precipitation preferences | Separate settings and availability |
| AF24 | Weather | Compare stale and unavailable mock provider states | Reference behavior unmeasured |
| AF25 | All | Navigate controls with keyboard and VoiceOver | Capture focus, labels and announcements |

Candidate policy tests below exercise independent model state only. They do not verify Apple's runtime, weather provider, alarms, notification delivery or calculator implementation.

## Follow-up source audit — 2026-12-01

- Reopened RPN guide at https://support.apple.com/en-mide/guide/calculator/calcc4fc3386/mac, lines 35–57: basic/scientific modes, Enter replacing Equals, exchange, roll, drop directly supported; page lists Tahoe 26 and Sequoia 15, not a build capture.
- Indexed explicit macOS 26 mode guide https://support.apple.com/en-mt/guide/calculator/calc22d50970/12.0/mac/26 supports Math Notes opening Notes; original 27 scope stays recorded. Regional copies not independent.
- Indexed stopwatch guide https://support.apple.com/guide/clock-mac/use-a-stopwatch-apdwf3f9543b/mac includes the full steps and supports lap recording, face choice, timing during sleep, resume after Stop; this is not an alarm-wake claim.
- Indexed explicit macOS 27 timer guide supports Stop Playing and concurrent timers; do not generalize media-stop support to reference 26B131 without version-specific evidence.
- Direct scientific, programmer, conversion and history guide requests returned HTTP 429; prior indexed source status is not an independently repeated full-text review. Keep semantic review open for these claims.
- Weather menu priority supported by indexed Apple guide https://support.apple.com/en-lamr/guide/weather-mac/apdwb2768d6e/mac; not a guarantee of refresh behavior.
- CI 46607538239 for c6f8a9a825d801ae4fe3007c4ad0487a3545db83 was reported successful in the preceding inspection; any new head requires a fresh CI check. Candidate timer validation and repeated-state tests are not runtime measurements.

Next: finish remaining source checks; no merge authorization from this note alone. L08ag is staged separately in PR #41 to avoid overlapping shared registry changes.
