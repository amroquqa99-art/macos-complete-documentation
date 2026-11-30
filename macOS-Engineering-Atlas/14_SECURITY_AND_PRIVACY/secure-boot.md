# `security.secure-boot` — Secure Boot

**السلوك الموثّق / Documented behavior.** على Mac بـApple silicon تبدأ الثقة من Boot ROM الذي يشغّل الشيفرة من الجذر، ويتحقق LLB من التواقيع ويحمّل LocalPolicy الموقّع من Secure Enclave، ويتحقق iBoot من ختم مجلد النظام الموقّع قبل تسليم التحكم للنواة. / On Apple silicon the chain of trust starts in the Boot ROM; LLB verifies signatures and loads the Secure Enclave–signed LocalPolicy; iBoot verifies the signed system volume seal before handing control to the kernel.

**استنتاج / Inference.** لا يذكر الدليل ما يُكشف بعد الوصول إلى شاشة الدخول؛ لا يجوز وصف نتائج كل تحقق داخلي بأنها مرئية للمستخدم. / The guide doesn't describe what is exposed after login, so internal verification results must not be described as user-visible.

**رصد مرجعي / Reference fixture.** وثّق المنصة والبناء ومسار بدء تشغيل عادي دون تغيير السياسة. / Record platform, build and normal startup without changing policy.

**الأدلة / Evidence:** `security.boot-chain`, `security.volume-seal`. [سجل الأدلة / Registry](../SOURCES.json).