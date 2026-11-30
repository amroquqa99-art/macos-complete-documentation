# `security.signed-system-volume` — Signed System Volume

**السلوك الموثّق / Documented behavior.** يحمي SSV سلامة محتوى مجلد النظام باستخدام ختم، بينما يعالج FileVault سرية بيانات المستخدم. / The SSV seal protects system-volume integrity; FileVault addresses user data confidentiality.

**رصد مرجعي / Reference fixture.** اجمع وصف تركيب المجلدات للقراءة فقط. هذا لا يختبر رفض ختم غير صالح. / Collect read-only mount evidence, which does not test rejection of an invalid seal.

**الأدلة / Evidence:** `security.volume-seal`, `security.volume-encryption`. [سجل الأدلة / Registry](../SOURCES.json).
