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

## L08ae — Audio/video devices, effects, handoff and accessibility (partial)

- `facetime.l08ae-audio-routing`: Microphone mute suppresses outgoing audio without muting incoming audio; microphone input and playback volume use separate system controls.
- `facetime.l08ae-mic-modes`: Voice Isolation and Wide Spectrum are documented for Mac models from 2018 onward, with distinct background-sound filtering goals.
- `facetime.l08ae-spatial`: FaceTime describes spatial audio on Apple silicon Macs.
- `facetime.l08ae-handoff`: FaceTime Handoff requires setup and macOS 13 / iOS 16 / iPadOS 16 or newer; switching to another device uses explicit switch controls.
- `facetime.l08ae-effects`: Video effects include framing, background blur, lighting, reactions, virtual backgrounds, desk view and presenter overlay; availability varies with camera, Mac and OS.
- `facetime.l08ae-edge-light`: Edge Light requires Apple silicon and macOS 26.2 or later.
- `facetime.l08ae-overlay`: Virtual backgrounds are disabled while large Presenter Overlay is active.
- `facetime.l08ae-photo-consent`: Enabling FaceTime Live Photos permits others to capture a Live Photo of the user; the setting is unavailable during a call, and both participants must enable it.
- `facetime.l08ae-photo-save`: The Photos app must have been opened at least once; group capture targets a participant tile; both people receive a capture notification.
- `facetime.l08ae-camera-selection`: Automatic camera selection considers connected cameras, recent use and prior app preferences; manual device selection is available.
- `facetime.l08ae-audio-devices`: Audio devices can be chosen explicitly or via the system setting; when no devices are listed, built-in hardware is used.
- `facetime.l08ae-filter`: Unknown caller silencing routes calls to voicemail; unknown-number filtering can target all or only international numbers.
- `facetime.l08ae-spam`: Suspected spam calls are silenced, listed separately and hidden from the Lock Screen.
- `facetime.l08ae-relay`: Calls from iPhone has a Mac toggle; carrier-supported Wi-Fi Calling upgrade may allow calls when the iPhone is powered off or on a different network.
- `facetime.l08ae-rtt`: RTT calling requires Wi-Fi Calling and carrier/regional support, and may fall back to TTY depending on network conditions.
- `facetime.l08ae-web-requirements`: Android and Windows browser joining requires WebRTC support, internet and microphone; video calls additionally need a camera and H.264 encoding support.
- `facetime.l08ae-captions-settings`: Live Captions requires Apple silicon and supported languages/regions; a setting can scope captioning to FaceTime and appearance is configurable.
- `facetime.l08ae-caption-processing`: Live Captions audio processing is on-device; first activation downloads language data and requires internet.

Independent Linux proposal: separate input mute, output volume and input DSP; resolve explicit device selection before automatic routing, and expose disconnection rather than silently substituting an unapproved camera. Treat call migration as a transaction with acknowledgement before old-session release. Require both participant preferences and a capture indicator for candidate Live Photo capture, and gate rendering effects by detected capabilities. Keep caption audio processing local by default and separate language-data provisioning. Carrier relay, RTT and unsupported browser paths need honest availability states. Do not infer Apple codec, lighting, camera ranking or DSP algorithms from public controls. See [fixtures](../25_TEST_SCENARIOS/facetime-l08ae.md).

Research 2026-11-30: indexed complete sections for audio, Handoff, video effects, Live Photo, device choice, call filtering, iPhone relay, requirements, caption controls and on-device captioning; 105117 indexed scoped excerpt and direct request returned HTTP 429. Regional variants are not independent evidence. No reference Mac, independent reviewer or actual audio/camera/telephony service. Open gaps: call recording and captions interpreter details, exact timing, device hotplug fallback, consent races, accessibility focus and labels, effect geometry/curves, carrier-specific behavior and network interruptions.
