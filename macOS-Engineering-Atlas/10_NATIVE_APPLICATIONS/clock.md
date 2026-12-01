# `app.clock` — Clock

**السلوك الموثّق / Documented scope.** يقدم التنبيهات والمؤقت والساعة العالمية وStopwatch. / Provides alarms, timers, World Clock and Stopwatch.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** شغّل مؤقتًا قصيرًا وسجّل صوت التنبيه وإمكانية إيقافه. / Exercise a short timer and record dismissal and audible cues.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.clock`. [سجل الأدلة / Registry](../SOURCES.json).

## L08af — Operational contracts (partial)

- `clock.l08af-world`: World Clock presents city time and sunrise/sunset, supports reordering and deletion, and allows independently configured widgets.
- `clock.l08af-alarm-options`: Alarms accept weekday recurrence, label, sound, snooze enablement and snooze duration.
- `clock.l08af-alarm-stop`: Stopping an activated alarm dismisses it until its next scheduled occurrence; disabling an alarm prevents notifications until enabled again.
- `clock.l08af-stopwatch`: Stopwatch offers analog/digital faces and lap recording; elapsed timing continues while another app is open or the Mac sleeps; Start after Stop resumes from the stored time.
- `clock.l08af-timer-state`: Timers can pause, resume or cancel; active countdown continues in other apps and during sleep.
- `clock.l08af-timer-media`: Stop Playing is an alternative timer-end action for media playback.
- `clock.l08af-timer-multiple`: Multiple separately named timers support presets, recent starts, sound changes and repeat or stop from completion notifications.

Independent Linux design: Use civil time and timezone identifiers for alarms, monotonic suspend-aware elapsed time for duration timers, and distinct persistent identities for timers. Define DST gap/fold policy, suspend/resume and missed-deadline behavior explicitly. Do not assume alarms wake a sleeping Mac from the timer documentation. Gate media stop actions to the appropriate authorized session.

Research 2026-11-30: Apple indexed guide bodies as recorded in SOURCES.json. No direct page fetch or empirical measurement for this batch; first-party evidence only. See [reference fixtures](../25_TEST_SCENARIOS/utility-apps-l08af.md). Remaining gaps: DST fold/gap, wake delivery, system clock changes, reboot persistence, alarm delivery under Focus, notification races, stopwatch precision and UI accessibility.
