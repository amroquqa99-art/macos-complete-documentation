# `input.keyboard` — Keyboard

**السلوك الموثّق / Documented behavior.** قارن لوحة مدمجة وأخرى سلكية أو Bluetooth. موقع المفتاح ليس بالضرورة الحرف الناتج أو الأمر. / Device connection, key layout and command dispatch are different layers.

**رصد مرجعي / Reference fixture.** اكتب نفس الموضع مع تخطيطين وسجّل الجهاز ومصدر الإدخال والناتج. / Log the same physical key under two layouts.

**الأدلة / Evidence:** `input.devices`, `input.key-routing`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-06 — Shared interaction semantics (partial)

- `g27-06.gtk-ime`: GTK input method context delivers committed text separately from shortcut events.
- `g27-06.gtk-routing`: GTK key routing distinguishes window-level mnemonic/accelerator handling, focused widget dispatch and capture/target/bubble phases; consumed events stop propagation.

Independent Linux candidate: Preserve IME preedit and committed text; route keyboard shortcuts by owner, modal scope and focused widget. Use explicit mappings rather than global Super/Ctrl substitution. No duplicate dispatch across shell and application; respect reserved host bindings and accessibility.

[Unified control contracts](../G27_06_UNIFIED_CONTROLS.md). Geometry, animation, accessibility traversal and defaults on 26B131 are not measured.
