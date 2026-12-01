# `fs.spotlight-indexing` — Spotlight Indexing

**السلوك الموثّق / Documented behavior.** على البناء المرجعي يتطلب قرار الاستبعاد قراءة Privacy & Security، لا استنتاجًا من نتيجة بحث واحدة. / Exclusion and indexing policy require explicit settings evidence.

**رصد مرجعي / Reference fixture.** ثبّت ملفًا واحدًا، تحقّق من ظهوره، ثم اختبر مكان الاستبعاد إن وُجد دون تعديل إعدادات دائمة. / Stage one file, confirm it appears, then test documented exclusion paths without permanent changes.

**الأدلة / Evidence:** `fs.metadataquery`, `spotlight.actions`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-11 — Search, launcher and actions (partial)

- `g27-11.provider-lifecycle`: GNOME SearchProvider2 distinguishes initial/refined queries, result metadata and activation. Providers should support overlapping asynchronous requests without opening or changing application UI just to search.
- `g27-11.provider-settings`: GNOME provider registration uses a desktop ID and D-Bus identity; user settings control provider inclusion and order. Result activation is distinct from launching a full search view.

Independent Linux candidate: Use asynchronous local providers with scope and permissions checked before query and display. Cancel superseded requests, revalidate metadata and target before activation, report partial index coverage. Correct duplicate spotlight.actions evidence label.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.
