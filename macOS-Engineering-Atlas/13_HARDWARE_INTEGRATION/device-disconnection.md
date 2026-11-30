# `hw.device-disconnection` — Device Disconnection

**السلوك الموثّق / Documented behavior.** فصل جهاز يزيل قدرة؛ افصل اختفاء الاكتشاف عن تحديث حالة التطبيق. وسيط التخزين يتطلب مسار إخراج آمن. / Detach and app fallback are separate. Safely eject storage before disconnecting.

**رصد مرجعي / Reference fixture.** افصل شاشة ثم جهاز إخراج بعد تسجيل الحالة، واختبر التخزين بمسار إخراج فقط. / Test screen/audio removal and use safe eject for storage.

**الأدلة / Evidence:** `windows.display-work-area`, `fs.external`. [سجل الأدلة / Registry](../SOURCES.json).
