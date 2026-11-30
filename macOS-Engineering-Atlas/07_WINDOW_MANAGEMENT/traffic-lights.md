# `window.traffic-lights` — Standard title-bar controls

**Scope / النطاق:** standard close, minimize and green control entry points / مداخل الإغلاق والتصغير والتحكم الأخضر القياسية.

| Aspect | العربية / English |
|---|---|
| Inputs | زر الإغلاق يغلق النافذة عند قبول الطلب؛ الأصفر يصغّرها؛ الأخضر يدخل Full Screen لنافذة مدعومة ويعرض خيارات ترتيب عند التحويم. / Close requests window closure, yellow minimizes, green enters supported Full Screen and can expose layout options on hover. |
| Presence | `standardWindowButton(_:)` قد يعيد `nil`؛ ميّز زرًا مفقودًا عن زر موجود غير قابل للتفعيل. / A requested control can be absent; distinguish missing from disabled. |
| Edge | لا تفترض أن اللوحات وSheets تملك نفس الأزرار. قارن نافذة عادية ومعدّلة، وافحص أسماء الإجراءات عبر الوصول. / Compare different window classes and accessibility actions. |
| Translation | افصل دلالة الزر عن لونه، واشتق التفعيل من إمكانات النافذة. / Decouple semantic action from color and derive enablement from capabilities. |
| Verification | `WIN-15`: اختبر وجود الأزرار والإجراءات بصورة منفصلة، واجمع لقطات idle/hover/pressed عند توفر Mac. / Verify presence separately from dispatch; capture interaction states on hardware. |

**Evidence / الدليل:** `windows.optional-controls`, `windows.commands`, `windows.full-screen-controls`, `windows.tile-entry`. Pixel dimensions and hover timing remain unknown / الأبعاد وتوقيت التحويم غير مقاسين.
