# `input.trackpad` — Trackpad

**السلوك الموثّق / Documented behavior.** يفصل الدليل قوة النقر والنقر باللمس والتمرير والإيماءات؛ بعضها مشروط بنوع الجهاز. / Click pressure, tap-to-click and gesture settings are separate and device-dependent.

**رصد مرجعي / Reference fixture.** ثبّت الجهاز وسجّل النقر الحقيقي واللمس عند تشغيل Tap to click وإيقافه. / Compare enabled and disabled tap-to-click on the same hardware.

**الأدلة / Evidence:** `input.trackpad-settings`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-03 — Current experience contracts (partial)

- `g27-03.linux-cancel`: Changing finger count can cancel the previous gesture and start a new one; consumers must handle distinct lifetimes.
- `g27-03.linux-deltas`: libinput exposes relative swipe movement and absolute pinch scale; direction/action interpretation belongs to the consumer.
- `g27-03.linux-hardware`: Partial multitouch devices and software button regions can limit gesture recognition. This is a Linux capability constraint, not Mac behavior.
- `g27-03.linux-hold`: Hold events are not reliable substitutes for tap-to-click; cancellation does not imply fingers have been lifted.
- `g27-03.space-swipe`: The introductory guide describes horizontal four-finger trackpad swipes for desktop switching.

Independent Linux candidate: One compositor gesture owner. Track begin, update, end/cancel, device, finger count, generation and workspace target. Normalize continuous movement by configured travel distance, preserve progress during reversals, commit only after a valid uncancelled end. Do not use hold as tap recognition or treat unsupported fingers as a known action. Preserve keyboard fallback. Thresholds and animation physics are candidate parameters until measured.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
