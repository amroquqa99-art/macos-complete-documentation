# `hw.notch-aware-layout` — Notch-aware Layout

**السلوك الموثّق / Documented behavior.** `safeAreaInsets` قد تعكس بيت الكاميرا؛ مسار Full Screen النظامي يتولى وضع المحتوى ضمن المنطقة الآمنة حسب Apple. / AppKit safe insets account for camera housing; system fullscreen and custom fullscreen differ.

**رصد مرجعي / Reference fixture.** قارن عرضًا بشق وآخر دونه مع نفس نافذة الاختبار ومسار Full Screen. / Measure usable bounds on outputs with and without a housing.

**الأدلة / Evidence:** `hw.safe-area`. [سجل الأدلة / Registry](../SOURCES.json).
