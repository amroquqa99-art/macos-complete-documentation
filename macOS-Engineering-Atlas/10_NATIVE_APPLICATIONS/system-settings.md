# `app.system-settings` — System Settings

| Fields | العربية / English |
|---|---|
| 1–4: identity, purpose, location | `app.system-settings`؛ تطبيق إعدادات النظام، منفصل عن Settings في قائمة كل تطبيق. / System configuration app, distinct from each app’s Settings menu. |
| 5: history | فرق System Preferences والإصدارات السابقة يحتاج مقارنة مستقلة. / System Preferences era comparison pending. |
| 6–9: visual, geometry, material, layering | شريط جانبي يختار مجموعة، ومنطقة خيارات. الأبعاد والمواد وترتيب التركيب `UNKNOWN`. / Sidebar selects a pane with options; geometry and materials unknown. |
| 10–12: states, triggers, transitions | النموذج الوصفي: فتح التطبيق، تحديد مجموعة، تغيير قيمة، إظهار المساعدة حيث توجد. الشارة قد تدل على إجراء مطلوب مثل إكمال iCloud (`settings.navigation`). / Open app, select pane, edit option, show available help. A badge can signal pending action such as incomplete iCloud setup. |
| 13–14: input, output | مثال موثق: `Desktop & Dock > Magnification` ثم تحويم على أيقونة؛ افصل تعديل القيمة عن الأثر الخارجي. / Example: `Desktop & Dock > Magnification`, then hover over an icon; distinguish editing from downstream effect. |
| 15–16: motion, sound | الانتقال بين المجموعات وأصوات النظام الخاصة بالخيارات `UNKNOWN`. / Pane-transition timing and settings-specific audio unknown. |
| 17–18: dependencies, relations | `shell.dock`, `ecosystem.icloud`, `security.app-permissions`, `ax.reduced-motion`. واجهة الإعداد ليست مالك تنفيذ كل خدمة. / Pane UI is separate from the services whose settings it exposes. |
| 19: public APIs | لا عقد عام موثق هنا للتلاعب العابر بالتطبيقات في هذه القيم. / No cross-app setting-manipulation API established here. |
| 20–23: edge cases, preferences, accessibility, variants | الخيارات تتغير حسب الجهاز والتطبيقات المثبتة. اختبر حساباً قياسياً مقابل مدير، وإعداداً مداراً، والتنقل بـ VoiceOver؛ الحالة الفعلية غير مرصودة. / Options vary with Mac and installed apps. Capture standard/admin, managed options and VoiceOver traversal separately. |
| 24–25: implementation | اقتراح: يعلن موفّر كل صفحة إمكانية العرض وحالة الخيار ونتيجة الكتابة؛ لا تعرض نجاحاً قبل تأكيد المالك. / Candidate: each pane provider reports availability, current state and write outcome; await acknowledgement. |
| 26–29: evidence, tests, acceptance, sources | `apple.settings.guide`, `apple.dock.settings`. سجّل قيمة التكبير، غيّرها وافحص الأثر، ثم استعد القيمة؛ تحقّق من بقاء الإعدادات غير المرتبطة مستقلة. / Record magnification, change, observe and restore; ensure unrelated settings are unaffected. |
| 30–32: confidence, unknowns, limits | `VERIFIED_OFFICIAL` للتنقل والأمثلة، `UNKNOWN` لجرد المجموعات الكامل والافتراضات والسياسات وتوقيت كتابة التفضيلات. / Official for documented navigation; complete panes, defaults, policy and persistence timing unverified. |
