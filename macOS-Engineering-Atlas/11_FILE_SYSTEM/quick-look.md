# `fs.quick-look` — Quick Look

**السلوك الموثّق / Documented behavior.** Space bar يعرض معاينة مدعومة دون فتح تطبيق؛ تتطلب بعض الملفات ملحقًا. / Preview availability depends on file type and extensions.

**رصد مرجعي / Reference fixture.** قارن ملفات بصرية ونصية وPDF؛ سجّل النوع الذي يحتاج ملحقًا إضافيًا. / Compare image, text and PDF files; record which type needs an extra plug-in.

**الأدلة / Evidence:** `fs.quicklook`, `fs.quickactions`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.dismiss`: Space or the window close control dismisses Quick Look.
- `g27-08.multi-selection-order`: For multiple selected items the last selected item is shown first; Command-Return opens an index grid.

Independent Linux candidate: Keep ordered selection and active preview identity separate. Cancel old provider tasks on selection changes; read-only preview by default, explicit edit transaction. Grid and single-view modes share identity; restore valid focus on dismissal.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.
