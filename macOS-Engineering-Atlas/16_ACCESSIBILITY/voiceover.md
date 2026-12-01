# `ax.voiceover` — VoiceOver

**السلوك الموثّق / Documented behavior.** VoiceOver قارئ الشاشة وله مؤشر تنقل؛ اضبطه بـCommand-F5 في المسار الموثق. VO modifier ليس مفتاح التركيز العادي. / VoiceOver has its own navigation cursor; Command-F5 toggles it in the documented setup. Track VO focus separately.

**رصد مرجعي / Reference fixture.** انتقل بين عنصرين وفعّل أحدهما ثم قارن الاسم والدور والحالة مع التركيز المرئي. / Navigate and activate items; compare spoken name, role and state with visual focus.

**الأدلة / Evidence:** `ax.voiceover-navigation`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.atspi-action-focus`: AT-SPI exposes action invocation and focus requests separately; geometry is meaningful only for visible and showing objects.
- `g27-10.orca-boundary`: Orca provides speech and refreshable braille through AT-SPI-compatible apps; this does not establish equivalence to VoiceOver.

Independent Linux candidate: Native AT-SPI and Orca are candidates. Expose names, roles, values, focus, selection and action events; retain visible focus independently of screen-reader cursor. Do not assume all applications expose the same tree or command set.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.
