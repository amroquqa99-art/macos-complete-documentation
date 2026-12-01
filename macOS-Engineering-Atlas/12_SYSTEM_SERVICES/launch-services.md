# `service.launch-services` — Launch Services

**السلوك الموثّق / Documented behavior.** فتح موقع عبر `NSWorkspace.open(_:)` يبلغ نجاحًا أو فشلًا؛ ربط نوع الملف بتطبيق له مسار إعدادات منفصل. / Open reports success; binding resolution is separate.

**رصد مرجعي / Reference fixture.** قارِن فتح أنواع ملفات بدائل وتعلم الأخطاء. / Open alternate file types and record resolution failures explicitly.

**الأدلة / Evidence:** `shell.app-entry-points`, `fs.trash`, `fs.open`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-11 — Search, launcher and actions (partial)

- `g27-11.launch-not-ready`: Successful GIO launch does not guarantee successful startup; file and URI arguments and activation context have separate handling.

Independent Linux candidate: Delegate launch to registered application adapters, use typed file/URI arguments and authorized activation context; distinguish requested, accepted, window-visible and failed/unknown readiness. Never construct a shell command from result text.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.
