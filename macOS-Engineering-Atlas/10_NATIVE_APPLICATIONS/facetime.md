# `app.facetime` — FaceTime

**السلوك الموثّق / Documented scope.** يجري مكالمات صوتية ومرئية. / Supports video and audio calls.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** قارن حالة بدء المكالمة والرفض على حسابين؛ لا تسجّل محادثة حقيقية. / Compare call initiation and rejection with test accounts.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.facetime`. [سجل الأدلة / Registry](../SOURCES.json).

## L08ad — Call admission, capture scopes and synchronized playback (partial)

- `facetime.l08ad-call`: Call initiation accepts contact names, phone numbers or email addresses; the caller selects video or audio.
- `facetime.l08ad-group`: Group FaceTime supports up to 32 people; the add-participant controls differ for audio and video calls.
- `facetime.l08ad-decline`: Incoming calls offer answering, declining, replying by message or scheduling a callback reminder.
- `facetime.l08ad-capture`: Sharing supports a full screen, an individual window or all windows of a selected app; it may start from the window's maximize control.
- `facetime.l08ad-capture-change`: During sharing, the user can add windows, replace the selected app, or remove individual windows or apps.
- `facetime.l08ad-capture-stop`: Stopping screen sharing or ending the call terminates the screen-sharing session.
- `facetime.l08ad-link-lifecycle`: Links can be generated for a new or ongoing call; deleting one's own link prevents further joining through it.
- `facetime.l08ad-link-moderation`: The link creator can manage joining; another Apple-device participant gains moderation capability after at least 30 seconds in the call.
- `facetime.l08ad-link-removal`: A caller who has been in the call for 30 seconds or less may be removed and cannot rejoin that call.
- `facetime.l08ad-remote`: Remote control is documented for one-to-one calls between Macs on macOS 14 or later, with screen sharing and a separate user approval.
- `facetime.l08ad-remote-revoke`: The screen owner may deny or stop control; sensitive system operations may be restricted.
- `facetime.l08ad-web`: Android and Windows participants may join via compatible Chrome or Edge browsers and host admission; web participation does not include screen sharing or SharePlay.
- `facetime.l08ad-playback`: SharePlay synchronizes authorized media playback and shared playback controls; media volume adapts to conversation.
- `facetime.l08ad-entitlement`: Each participant needs access to the content; device, region and service availability constrain shared playback. Supported live sports require macOS 15.2 or later.
- `facetime.l08ad-autostart`: SharePlay can be enabled globally and automatic participation configured per compatible app.

Independent Linux design: separate invitation, admission, call membership, moderation authority, capture scope, remote-input authorization and media entitlement. Deny remote input until explicit consent; revoke on stop sharing or call end. Do not assume browser feature parity or that a common playback clock grants content access. The 30-second moderation boundary is documented, but reference clock/race behavior remains unmeasured. See [fixtures](../25_TEST_SCENARIOS/facetime-l08ad.md).

Research 2026-11-30: direct Apple Get started (74–99), 27 screen sharing (69–105), 27 link (69–108). Remote-control and SharePlay direct requests returned HTTP 429; their indexed bodies were available. Browser support article and SharePlay settings indexed bodies available. No independent runtime evidence, no call, no service implementation. Gaps: actual group counting boundary, admission races, capture authorization and transient windows, remote-control restrictions, device handoff, audio/video modes, accessibility, rendering and network/codec details.
