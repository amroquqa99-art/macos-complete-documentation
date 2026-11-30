# Implementation Readiness / جاهزية التنفيذ

البسط: الوحدات التي يستطيع مراجع مستقل تصميمها بالمواصفة والتحقق منها بالاختبارات دون سؤال جوهري؛ المقام: الوحدات المستهدفة المقبولة للترجمة. / Count units an independent implementer can design and verify from the spec without material unanswered questions over the declared translation scope.

مقترح Dock يحدد الحدود والبدائل، لكنه ينتظر تنفيذ ومراجعة مستقلة. / Dock has a candidate design, capability boundaries and fallbacks; implementation and independent review remain pending.

تُصنَّف طبقات الترجمة الأخرى في [19_LINUX_IMPLEMENTATION](../19_LINUX_IMPLEMENTATION/README.md): مسارات `direct`/`framework` و`shell`/`compositor` و`service` لها حدود موثّقة من مصادر المشروع، في حين صُنفت Apple Accounts وiCloud وFind My وiPhone Mirroring وTouch ID وGatekeeper/Notarization/SIP/TCC/SSV كـ`exclusive` أو`incomplete`. لا يوجد تنفيذ أو مقارنة مضيف بعد. / Other translation layers declare sourced boundaries; Apple-exclusive mechanisms are classified `exclusive`/`incomplete`. No host run or comparison exists.
