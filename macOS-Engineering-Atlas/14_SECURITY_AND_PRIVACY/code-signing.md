# `security.code-signing` — Code Signing

**السلوك الموثّق / Documented behavior.** يدعم التوقيع تحديد مصدر الكود وكشف التعديل؛ لا يضمن خلوّه من العيوب ولا يقرّر إطلاقه منفردًا. / Signing supports provenance and tamper detection; it neither proves software safe nor independently determines launch policy.

**رصد مرجعي / Reference fixture.** افحص التوقيع لنسخة موزّعة معلومة وسجّل قرار التشغيل كقياس مستقل. / Inspect the signature of a known distribution artifact separately from launch behavior.

**الأدلة / Evidence:** `security.signing`, `security.launch-policy`. [سجل الأدلة / Registry](../SOURCES.json).
