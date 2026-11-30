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
