# `edge.error-recovery` — Error Recovery

**السلوك الموثّق / Documented behavior.** توفر الواجهة حالة خطأ أو تعذر؛ ينبغي لسيناريو الاسترداد أن يميز بين بقاء التعديلات والنجاح بعد إعادة المحاولة. / Unavailable content can explain an error; a recovery fixture should distinguish preserved edits from a successful retry.

**رصد مرجعي / Reference fixture.** اختبر فشل حفظ اصطناعيًا وإلغاء نافذة الحفظ ثم أعد المحاولة وتحقق من محتوى المستند. / Exercise a synthetic save failure, cancel and retry; compare document contents.

**الأدلة / Evidence:** `edge.empty-view`, `windows.close-veto`. [سجل الأدلة / Registry](../SOURCES.json).
