# FaceTime L08ae reference fixtures (not run)

Use disposable consenting test accounts and devices; record exact OS, hardware, connected devices, language, network, carrier, permissions and event timestamps. Do not make real emergency calls, record unsuspecting participants or capture personal data.

| ID | Procedure | Documented expectation / unknown |
|---|---|---|
| AE1 | Mute outgoing mic while remote audio plays | Incoming audio remains audible |
| AE2 | Change input gain and output volume independently | Distinct system controls |
| AE3 | Compare eligible devices and mic modes using synthetic noise | Voice Isolation vs Wide Spectrum; actual DSP unmeasured |
| AE4 | Compare spatial audio on supported and unsupported hardware | Hardware-dependent; position/rendering unmeasured |
| AE5 | Hand off active call between compatible devices | Explicit switch; race and failure behavior unknown |
| AE6 | Compare video effect availability across camera/OS/hardware | Conditional feature set |
| AE7 | Toggle Edge Light on eligible Mac and older configurations | Apple silicon and macOS 26.2+ requirement |
| AE8 | Enable large Presenter Overlay and virtual background | Documented incompatibility |
| AE9 | Disable Live Photos for one participant; attempt capture | Both participants' settings required |
| AE10 | Capture consenting test participant; inspect notifications and Photos | Both notified; Photos previously initialized |
| AE11 | Select camera manually and automatically; disconnect chosen camera | Selection controls; hotplug fallback unknown |
| AE12 | Select specific audio devices or system default | Distinct routing preference |
| AE13 | Exercise unknown-caller and spam filtering on disposable accounts | Silence/voicemail/list behavior; classifier unknown |
| AE14 | Compare iPhone relay network configurations with a test carrier | Upgrade may enable off-network/powered-off use |
| AE15 | Exercise RTT with supported non-emergency test numbers | Availability and TTY fallback; no emergency tests |
| AE16 | Compare web audio/video device requirements | Browser and H.264 capability gates |
| AE17 | Activate supported Live Captions for FaceTime only | Language download first use, on-device processing |
| AE18 | Observe captions styling and accessible focus | Documented controls; timing/accuracy unmeasured |

The Python model below tests an independent local policy; it does not execute Apple services, real audio, camera, lighting, calls, or accessibility runtime.
