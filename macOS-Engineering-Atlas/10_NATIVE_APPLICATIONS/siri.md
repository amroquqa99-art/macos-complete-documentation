# `app.siri` — Siri

**السلوك الموثّق / Documented scope.** مساعد يستجيب للطلبات في السياقات المدعومة؛ Siri AI Beta حالة منفصلة. / Assistant for supported requests; Siri AI Beta is a distinct mode.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** تحقق من ظهور الوسيلة المدعومة وسجّل اللغة ونوع Siri، دون إجراء خارجي. / Record language and Siri mode using a non-mutating request.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.siri`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-11 — Search, launcher and actions (partial)

- `g27-11.conditional-model`: Use Model requires Apple Intelligence; conversational actions require Siri AI enabled, with beta, language, hardware and service limits.

Independent Linux candidate: Optional independent AI provider, isolated from baseline search. Only selected, authorized context; disabled by default candidate; show capability, language, network and model limitations. No Apple account or Siri service interoperability promise.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.
