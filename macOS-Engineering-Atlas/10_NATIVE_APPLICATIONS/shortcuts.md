# `app.shortcuts` — Shortcuts

**السلوك الموثّق / Documented scope.** يشغّل أو يبني اختصارات مكوّنة من إجراءات. / Runs or composes automation actions.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** جرّب سلسلة بسيطة مع مدخل صالح ومفقود وسجّل توقفها. / Compare a valid and missing input for a simple shortcut.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.shortcuts`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-11 — Search, launcher and actions (partial)

- `g27-11.action-examples`: The documented action examples include text transformation, bounded random number, translation, adding a file to a note, music recognition and communication.
- `g27-11.quick-key`: A quick key can be assigned or edited, can take an inline argument, and suggested keys may be assigned after a first execution.

Independent Linux candidate: Register typed action schemas and unique quick keys scoped to authorized actions. Explicit invocation, validate required arguments, revalidate target and confirm consequential actions. No implicit execution from query or model output.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.
