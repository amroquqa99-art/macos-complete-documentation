# `hw.hdr` — HDR

**السلوك الموثّق / Documented behavior.** خيار HDR يعتمد على الشاشة والمسار. شاشة تدعم HDR لا تضمن أن كل محتوى يعرض بنطاق عالٍ. / HDR availability is output-dependent and separate from content encoding.

**رصد مرجعي / Reference fixture.** سجّل حالة HDR الابتدائية، وقارن مادة SDR وHDR مع توثيق الشاشة وملف اللون والمخرج. أعِد الحالة الابتدائية. / Record the initial HDR state, compare known SDR and HDR samples with a declared output and profile, then restore.

**الأدلة / Evidence:** `hw.displays`. [سجل الأدلة / Registry](../SOURCES.json).
