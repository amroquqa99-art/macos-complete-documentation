# `input.keyboard` — Keyboard

**السلوك الموثّق / Documented behavior.** قارن لوحة مدمجة وأخرى سلكية أو Bluetooth. موقع المفتاح ليس بالضرورة الحرف الناتج أو الأمر. / Device connection, key layout and command dispatch are different layers.

**رصد مرجعي / Reference fixture.** اكتب نفس الموضع مع تخطيطين وسجّل الجهاز ومصدر الإدخال والناتج. / Log the same physical key under two layouts.

**الأدلة / Evidence:** `input.devices`, `input.key-routing`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-06 — Shared interaction semantics (partial)

- `g27-06.gtk-ime`: GTK input method context delivers committed text separately from shortcut events.
- `g27-06.gtk-routing`: GTK key routing distinguishes window-level mnemonic/accelerator handling, focused widget dispatch and capture/target/bubble phases; consumed events stop propagation.

Independent Linux candidate: Preserve IME preedit and committed text; route keyboard shortcuts by owner, modal scope and focused widget. Use explicit mappings rather than global Super/Ctrl substitution. No duplicate dispatch across shell and application; respect reserved host bindings and accessibility.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.repeat`: Keyboard settings expose separate repeat-rate and initial-delay controls.

Independent Linux candidate: Probe per-device keymap and repeat settings; delay and rate independent. Distinguish accepted key repeat, held modifier, function row and hardware availability. Do not assume Fn can be intercepted by desktop software.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.

## G27-17 — Control microstates (partial)

- `g27-17.text-input`: Custom text views can implement NSTextInputClient, including marked-text handling and command dispatch. Independent Linux candidate: Keep IME composition, committed text, selection and undo history separate; no global keyboard remap that consumes composing input.
- `g27-17.key-routing`: The input manager interprets keyboard input as inserted text or commands. Independent Linux candidate: Use native toolkit IME and action routing; test repeated keys and command collisions.

[Shared microstate fixtures](../G27_17_CONTROL_MICROSTATES.md). Indexed rolling documentation; no measured 26B131 geometry, timing or runtime acceptance.

## G27-18 — Visual reference and measurement

- `g27-18.capture-automation`: pyguitest is a beta desktop automation library with screenshot, accessibility, input and window providers across GNOME/KDE/Hyprland and macOS. Its validation describes one Mac 26 machine; it does not establish macOS 27 behavior.
- `g27-18.naturo-limit`: Naturo currently documents Windows 10/11 as its supported primary platform; macOS is coming soon and Linux is a placeholder. Do not select it for this atlas's current native desktop capture workflow.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.

## G27-20 — Menu bar, app menus and status extras

- `g27-20.menu-command-visibility`: Keep the same menu-item set visible; disable unavailable actions instead of hiding them. Preserve standard keyboard equivalents and expose app commands in the menu bar even when also available elsewhere.
- `g27-20.menu-item-state`: Menu items have independent enabled, hidden, checked/mixed, highlighted, badge, section-header, submenu, alternate and key-equivalent state. Automatic key-equivalent localization and mirroring are available.
- `g27-20.menu-validation-lifecycle`: NSMenuDelegate receives menuNeedsUpdate before display; item validation follows. Menu open/close, highlight and key-equivalent events are separate; slow menus can update incrementally. Revalidate the command target before dispatch.

[Menu bar and menu contract](../23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json) · [Full behavior map](../G27_20_MENU_BAR_MENUS.md). Exact geometry and menu tracking timings remain unmeasured.

## G27-21 — Dock, system overlays and Spotlight

- `g27-21.siri-ai-capability-gate`: Siri AI beta on macOS 27 requires an Apple Intelligence-capable Mac (M1 or later, or MacBook Neo A18 Pro), matching device/Siri language and an eligible Apple Account region. It adds personal-context understanding, onscreen awareness and app actions.
- `g27-21.siri-ai-language-matrix`: Apple Intelligence lists 15 supported languages; Siri AI beta starts with English, French, Japanese, Korean, Portuguese and Spanish. Arabic is absent from both published lists; keep Arabic UI localization separate from Siri AI capability.

[System surface contracts](../23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json) · [Full system-surface specification](../G27_21_DOCK_OVERLAYS_SPOTLIGHT.md). All UI geometry and motion remain unmeasured; 27.3+ features are version-gated.
