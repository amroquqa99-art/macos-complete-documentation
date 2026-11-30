# `hw.restart` — Restart

**السلوك الموثّق / Documented behavior.** Restart يعيد الإقلاع، ويمكن رفض إعادة فتح النوافذ. لا تستنتج استرجاع المستند من ظهور نافذة. / Restart and app/window reopening are separate outcomes.

**رصد مرجعي / Reference fixture.** أعد تشغيل حساب اختبار بنافذة غير حساسة وقارن حالة التطبيق والمستند. / Compare startup and document state under controlled reopen settings.

**الأدلة / Evidence:** `hw.power-transitions`. [سجل الأدلة / Registry](../SOURCES.json).
