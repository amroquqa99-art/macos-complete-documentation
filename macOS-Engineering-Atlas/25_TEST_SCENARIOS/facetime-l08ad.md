# FaceTime L08ad reference fixtures (not run)

Use synthetic participants and consented test devices. Record exact OS version, role, call ID, join time, consent and screen selection. No personal media or real remote control of another person's computer.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| AD1 | Initiate video and audio calls with test identities | Distinct modes and controls |
| AD2 | Decline incoming call, inspect message and callback options | Distinct decline actions |
| AD3 | Exercise group join limit with controlled test accounts | Documented 32 people; actual counting boundary to observe |
| AD4 | Generate link before and during call; delete own link | Link lifecycle and join revocation |
| AD5 | Admit or reject waiting guest | Explicit admission |
| AD6 | Compare creator and Apple participant moderation before/at/after 30 seconds | Documented boundary; actual clock unknown |
| AD7 | Remove new participant before/at/after 30 seconds | Documented eligibility and rejoin restriction |
| AD8 | Join via supported Chrome/Edge on test Android/Windows | No SharePlay or screen sharing on web |
| AD9 | Share entire screen, one window, all app windows | Distinct capture scopes |
| AD10 | Add and remove individual windows; replace app | Scope changes |
| AD11 | End sharing or call | Capture ends |
| AD12 | Compare remote control request/denial/consent in eligible one-to-one call | Separate control authorization |
| AD13 | Revoke control; end sharing; compare restricted sensitive operations | No continued input; actual restricted set to observe |
| AD14 | Compare entitled and non-entitled SharePlay participants | Access prerequisite; shared controls |
| AD15 | Change global and app-specific SharePlay settings | Separate auto-start preference |
| AD16 | Observe focus and accessibility of call controls | Unmeasured |

Independent policy tests do not implement FaceTime or a real network/capture service.
