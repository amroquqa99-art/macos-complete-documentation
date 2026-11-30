# `window.floating-panels` — Floating panels

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | `NSPanel` نافذة معاونة؛ يحدد `isFloatingPanel` جانب العرض العائم. التاريخ مؤجل. / Auxiliary window with a configurable floating mode. |
| 6–9: visuals | العلو في الترتيب وسياسة التركيز مستقلان؛ قياسات اللوحة والطبقات الخاصة بالمظهر غير متاحة. / Visual precedence does not establish focus; no geometry measurements. |
| 10–14: states and I/O | `becomesKeyOnlyIfNeeded` افتراضيًا `false`. عند التفعيل يرتبط التركيز بالحاجة لإدخال لوحة المفاتيح؛ اللوحة غير المنشّطة تستخدم `needsPanelToBecomeKey` في العرض الذي أصابته النقرة. / Key-on-demand and nonactivating panel view policy are distinct configuration paths. |
| 15–16: motion and sound | لا قياس لحركة أو صوت ظهور اللوحة. / No presentation motion or sound capture. |
| 17–19: dependencies and APIs | `NSPanel.isFloatingPanel`, `becomesKeyOnlyIfNeeded`, `worksWhenModal`, `NSView.needsPanelToBecomeKey`, `window.focus`, `window.z-order`. |
| 20–23: edge cases and accessibility | قارن زرًا بحقل نص؛ اختبر بقاء اللوحة عند تبديل التطبيق ومسار الوصول بلوحة المفاتيح. / Compare button and text-field interactions, deactivation and keyboard paths. |
| 24–25: implementation | افصل مستوى التركيب وقدرة التنشيط والتركيز. لا تعمّم نتيجة لوحة واحدة على كل اللوحات. / Model layer, app activation and keyboard focus separately. |
| 26–29: evidence and acceptance | `windows.panel-key-policy`. بدّل `becomesKeyOnlyIfNeeded` في تطبيق اختبار، وسجّل `isKeyWindow` عند النقر على زر وإدخال نص، دون تغيير مستوى اللوحة. / Toggle policy and log key status without changing the layer. |
| 30–32: status and limits | القيمة الافتراضية تخص خاصية AppKit؛ لا تعني أن كل لوحة مدمجة تستخدمها. / API default is not a claim about every built-in panel. |
