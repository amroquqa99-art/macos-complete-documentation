# `fs.tags` — Tags

**السلوك الموثّق / Documented behavior.** الوسوم تعمل مع الملفات المحلية وiCloud ويمكن البحث عنها في Finder وSpotlight. / Tags apply locally and in iCloud Drive and are discoverable.

**رصد مرجعي / Reference fixture.** أضف وسمين إلى ملف، بدّل الوسم، وتأكد من عدم تغيّر مسار الملف. / Apply two tags to a file, rename one, and verify the path is unchanged.

**الأدلة / Evidence:** `fs.tags`, `finder.views`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-08 — Finder workflow contracts (partial)

- `g27-08.folder-tint`: Finder documents an optional tag-based folder tint.
- `g27-08.list-tag-edit`: Tags can be edited through a displayed Tags column in list view; files and folders can have multiple tags.

Independent Linux candidate: Use stable tag IDs, independent display label and color; folder tint is a presentation preference not file identity. Probe metadata persistence by backend; report unsupported sharing or xattr capability rather than assume APFS compatibility.

[Cross-component workflows and fixtures](../G27_08_FINDER_WORKFLOWS.md). No reference-build capture.
