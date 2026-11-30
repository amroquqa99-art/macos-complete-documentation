# `edge.user-privileges` — User Privileges

**السلوك الموثّق / Documented behavior.** حساب المستخدم القياسي ليس مسؤولًا، وإذن تطبيق لمورد معين حد آخر منفصل. / Standard and admin accounts differ; app resource permission is a separate boundary.

**رصد مرجعي / Reference fixture.** قارن ظهور إجراء إداري في حسابين تجريبيين، وألغِ المطالبة دون إجراء تغيير دائم. / Compare the same admin action across test account roles and cancel before a persistent change.

**الأدلة / Evidence:** `edge.account-types`, `security.privacy-settings`. [سجل الأدلة / Registry](../SOURCES.json).
