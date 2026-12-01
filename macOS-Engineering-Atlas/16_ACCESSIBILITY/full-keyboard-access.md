# `ax.full-keyboard-access` — Full Keyboard Access

**السلوك الموثّق / Documented behavior.** يميّز العنصر المركّز ويدعم Tab وShift-Tab وSpace وأوامر للمناطق العامة؛ سلوك التطبيق المعتاد والميزة مساران مختلفان. / Highlights focused items and offers keyboard traversal and shell entry points.

**رصد مرجعي / Reference fixture.** نفّذ الوصول إلى القائمة والعودة إلى عنصر التطبيق وسجّل نقطة العودة دون مؤشر. / Test app-to-shell traversal and return without pointer use.

**الأدلة / Evidence:** `ax.keyboard-access`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-10 — Keyboard and accessibility contracts (partial)

- `g27-10.custom-reset`: Users may customize the focus highlight and default or advanced commands; restoring default bindings removes custom advanced bindings.
- `g27-10.group-traversal`: Documented keyboard access separates moving between interface elements, within a group, and moving between items.
- `g27-10.pass-through`: Pass-Through temporarily suspends Full Keyboard Access; ordinary Keyboard navigation is a separate preference.
- `g27-10.shell-commands`: Dedicated commands reach item search, application/window choosers, menu bar, Dock, Control Center and Notification Center; Commands Help lists the available commands.

Independent Linux candidate: Maintain focused element, group, traversal mode, highlight and pass-through separately. Shell entry routes require an authorized owner. Restore bindings only within this feature; never reset unrelated shortcuts. Full Keyboard Access is separate from basic Tab navigation and a screen reader.

[Keyboard and accessibility handoff](../G27_10_KEYBOARD_ACCESSIBILITY.md). Reference-build measurements and actual host integration remain open.
