# `fs.finder-search` — Finder Search

**السلوك الموثّق / Documented behavior.** Spotlight يوفر `NSMetadataQuery` كواجهة استعلام؛ ترتيب نتائج الواجهة لا يشتق من هذا العقد. / Spotlight offers a query API; UI ranking is separate.

**رصد مرجعي / Reference fixture.** ابحث بنص مطابق ثم بسمة وسجّل المجموعة والترتيب كملاحظتين منفصلتين. / Search by exact text then by attribute; record result set and order as separate observations.

**الأدلة / Evidence:** `fs.metadataquery`, `spotlight.actions`, `finder.views`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.scope-preference`: The default search scope can be the Mac, current folder or the most recently used scope.

Independent Linux candidate: Represent default scope separately from active scope and saved query. Each query carries a generation, authorized roots and provider; late results cannot replace newer ones. Index failure or incomplete coverage must be visible.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.
