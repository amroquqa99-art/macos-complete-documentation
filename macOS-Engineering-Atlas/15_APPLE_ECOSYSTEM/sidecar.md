# `ecosystem.sidecar` — Sidecar

**السلوك الموثّق / Documented behavior.** يجعل iPad شاشةً إضافية أو مرآة لسطح Mac؛ ليس تحكمًا في تطبيق iPad أصلي. / The iPad serves as a Mac display; it does not run the mirrored app as an iPad app.

**رصد مرجعي / Reference fixture.** قارن Extend وMirror ثم افصل iPad وسجّل إعادة ترتيب النوافذ. / Compare extension and mirroring then capture disconnect effects.

**الأدلة / Evidence:** `ecosystem.sidecar`. [سجل الأدلة / Registry](../SOURCES.json).
## G27-22 — Continuity, cross-device behavior and iCloud

**حدود الإصدار / Version boundary:** macOS 27.2.1 (26B131) unless a minimum OS or inherited 26.2+ behavior is explicitly stated. These are documented contracts, not native captures.

- `g27-22.sidecar-vs-universal-control`: Sidecar makes the iPad an external Mac display (extend or mirror); Universal Control leaves iPad apps on the iPad and shares Mac input. These are different display and input topologies and must not be merged into one mode.
- `g27-22.sidecar-direct-touch-27`: With macOS 27 and iPadOS 27, Sidecar adds expanded finger touch interaction with Mac windows and menus on the iPad. Earlier behavior centered on Apple Pencil, pointer devices and a limited set of gestures; this is a versioned change, not a universal older-build capability.
- `g27-22.sidecar-gesture-recognizers`: Apple's TN3212 identifies gesture recognizers as the supported path for iPadOS 27 Sidecar touch. Code relying on tracking loops or mouseDown/mouseDragged/mouseUp requires review; do not assume synthesized mouse events cover every touch gesture.

[Full feature matrix, exact image references and 84 acceptance fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
### Developer-level input and platform edge cases

- `g27-22.sidecar-touch-event-routing`: Direct Sidecar touch is delivered only through gesture recognizers. AppKit does not send these touches through the responder chain, local/global event monitors, NSApp or sendEvent; keyboard and scroll-wheel input retain their normal paths.
- `g27-22.sidecar-hit-testing`: AppKit gathers candidate recognizers from the hit-tested topmost sibling view up to the window when a touch begins. A transparent overlay or covering view can prevent an underlying recognizer from being gathered; view hierarchy and hitTest behavior therefore affect touch.
- `g27-22.sidecar-gesture-lifecycle`: Custom recognizers must handle cancellation and transition to ended, failed or cancelled. A recognizer left active can block later recognizers. Prefer built-in NSClick, NSPress, NSPan, NSMagnification and NSRotation recognizers when they fit.
- `g27-22.sidecar-scroll-coordination`: A touch recognizer that should yield to scrolling must opt into cancellability by scroll gesture. AppKit's exclusive gesture behavior, recognizer gathering and scrolling relationships must be tested together rather than assuming iOS gesture arbitration.
- `g27-22.sidecar-touch-capability-detection`: With a touch-capable Sidecar display connected, macOS 27's touch-capability query can report touch support for all displays, not only the Sidecar display. Avoid using a per-display boolean as a guarantee that every screen has a physical touch panel.
- `g27-22.sidecar-third-party-framework-emulation`: For non-touch-native embedded UI frameworks, AppKit can emulate mouse input from taps, pans, long presses, pinch and rotation. Apps adopting native touch can declare NSIsTouchNative to disable extra mouse emulation; test this boundary to avoid duplicate input.

[Full G27-22 developer contracts and test fixtures](../G27_22_CONTINUITY_AND_ICLOUD.md) · [Machine-readable contracts](../23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json).
