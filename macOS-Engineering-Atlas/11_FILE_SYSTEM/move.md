# `fs.move` — Move

**السلوك الموثّق / Documented behavior.** النقل يغيّر الموقع وليس المحتوى؛ عبر الأقراص قد يتحول إلى نسخة وحذف. / Moves change location, not content; cross-volume may copy-then-delete.

**رصد مرجعي / Reference fixture.** قارن النقل داخل القرص وبين قرصين بنفس الملف وسجّل المسار والحالة. / Compare same-volume and cross-volume moves and record path and state.

**الأدلة / Evidence:** `fs.filemanager`, `fs.hierarchy`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.gio-fallback`: GIO move uses native operations when supported, otherwise may copy and delete; its fallback does not handle directory moves. Cancellation, destination-exists and directory-merge errors are distinct.

Independent Linux candidate: Separate requested intent from actual backend capability. Native rename and cross-volume copy/delete are distinct. For independently implemented cross-volume transfer, do not remove source until destination has been verified; report partial results and cancellation honestly.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.
