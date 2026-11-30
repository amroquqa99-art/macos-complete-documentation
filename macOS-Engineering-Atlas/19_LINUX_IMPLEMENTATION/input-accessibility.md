# الإدخال والإتاحة على Linux / Linux input and accessibility

`INFERRED`: قارن المضيف الفعلي قبل ادعاء التطابق. / Candidate host-specific mappings, not verified parity.

| Area | Approach / المسار | Observable invariant / معيار قابل للرصد |
|---|---|---|
| Layout and shortcuts | `shell` for global bindings, `direct` for app bindings. Evaluate XKB layouts; keep application locale separate. / افصل خرائط المفاتيح عن لغة الواجهة. | Same fixture distinguishes physical key, produced character and action. / فرّق بين الموضع والحرف والإجراء. |
| Pointer and gestures | `compositor` for system acceleration and gestures, toolkit for app selection and drag. Consider libinput where supported. / افصل الأجهزة عن منطق التطبيق. | Device profiles and gesture end/cancel do not dispatch duplicate actions. / لا تنفّذ الإلغاء كإجراء مكرر. |
| Clipboard and DnD | `direct` through toolkits or host offers; session clipboard persistence is host-dependent. / افصل التفاوض على النوع عن الالتزام. | Unsupported offered formats and canceled drops don't mutate data. / الإسقاط المرفوض لا يغيّر البيانات. |
| Assistive technology | `framework` + `shell` where required. Evaluate AT-SPI for semantic roles, names, states, focus and actions. / اختبر شجرة الإتاحة لا الصورة وحدها. | Keyboard, reader and pointer complete the same task via distinct focus paths. / تحقق من النتيجة بكل وسيلة إدخال. |
| Voice and captions | `service` candidate with explicit source/permission handling; availability and hardware-dependent feedback may differ. / حدّد مصدر الصوت والموافقة واللغات. | Test using synthetic audio and distinguish command mode, passive transcription and capture stopped. / افصل الأمر والنص والتوقف. |
| RTL and locale | `direct` in toolkit; use direction-aware layout and locale formatters; validate shaping independently. / افصل المحاذاة والتشكيل والتنسيق. | Mixed Arabic/Latin text survives input, selection and clipboard without changing logical order. / تحقق من سلامة الترتيب المنطقي. |
