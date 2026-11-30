# مكتبة الأدلة / Evidence library

- [Claim registry / سجل الادعاءات](../SOURCES.json)
- [Vendored media provenance / مصادر الوسائط المحلية](../../docs/assets/SOURCES.md) and [machine-readable manifest / البيان الآلي](../../docs/assets/SOURCES.json)
- [Local visual gallery and video posters / معرض الصور وملصقات الفيديو](../../docs/media/README.md)

فحص بصمة ملف يثبت هويته قياساً إلى البيان. التحقق من موضعه في مصدر Apple يدعم نسبته؛ لا يثبت ظروف الالتقاط أو صحة كل تعليق تاريخي. مثال: ملف Mac OS 9 يشير اسمه إلى 9.0.4، والتعليق يشير إلى 9.2.2، لذلك النسخة الفرعية `CONFLICTING`.

The digest establishes byte identity against the manifest. Source placement supports attribution. Capture conditions and historical captions require separate evidence. For Mac OS 9, the filename indicates 9.0.4 and the caption 9.2.2; the point release is `CONFLICTING`.
