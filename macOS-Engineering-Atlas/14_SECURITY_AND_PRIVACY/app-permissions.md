# `security.app-permissions` — App Permissions

**السلوك الموثّق / Documented behavior.** إذن الكاميرا والميكروفون وتسجيل الشاشة فئات منفصلة يمكن متابعتها من Privacy & Security. / Camera, microphone and screen recording are distinct settings categories.

**رصد مرجعي / Reference fixture.** دوّن الحالة الابتدائية، وبدّل إذنًا ضيقًا لتطبيق اختبار، وتحقق من بقاء الإذن الآخر كما هو. أعد الإذن الأول إلى حالته الأصلية بعد الرصد. / Record the starting state, toggle one narrow test-app permission, verify a separate permission is unchanged, then restore the initial setting.

**الأدلة / Evidence:** `security.privacy-settings`, `security.protected-data`. [سجل الأدلة / Registry](../SOURCES.json).
