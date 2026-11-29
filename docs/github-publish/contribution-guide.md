# دليل المساهمة (Contribution Guide)

> كيفية المساهمة في مستودع macOS Complete Documentation على GitHub.

## 1. قبل البدء

- تأكد من أن جميع الملفات مكتملة ومُراجعة (builder check).
- راجع `docs/specs/2026-11-28-macos-27-golden-gate-design-doc.md` — الوثيقة المعتمدة يجب أن تكون جاهزة.
- اطلب أي استفسار حول التفاصيل الفرعية (history، features، ui-design، upgrades-maintenance).

## 2. أنواع المساهمات

| نوع المساهمة | الوصف |
|---|---|
| **تصحيح خطأ (Bugfix)** | تعديل ملف Markdown لإصلاح خطأ صغير. |
| **إضافة إصدار جديد** | إنشاء ملف `current-version/macos-XX-Y.Y.Z.md` وإضافة صف في `history/macos-version-timeline.md`. |
| **توسيع ميزات** | إضافة فقرة جديدة في `docs/features/apple-intelligence.md` أو `siri-ai.md`. |
| **تصميم UI** | إضافة قسم في `docs/ui-design/liquid-glass.md` أو `icons-typography.md`. |
| **نشر CI/CD** | تعديل ملف Action YAML في `.github/workflows/`. |

## 3. تنسيق الكود

- **Markdown** فقط (GFM).
- جداول، قوائم، روابط داخلية (مثل [Apple.com](https://www.apple.com/...))، وأرقام البناء (Build Numbers).
- لا تكتب كود برمجي؛ هذا وثيقة توثيقية.

## 4. عملية المراجعة (Review Process)

1. يقرأ أحد أعضاء الفريق (`reviewer`) الوثيقة.
2. يكتشف أي نقص (missing section، خاطئ تاريخ، رابط غير صالح).
3. يرد بملاحظات (comments) أو يطلب تصحيح.
4. بعد التعديل، يُرفع PR.

## 5. القواعد الأساسية

- **لا تقم بتعديل محتوى Apple** (أسماء، لقطات شاشة، أيقونات Apple) دون إذن.
- **استخدم MIT License** للنصوص.
- **التاريخ**: استخدم تواريخ حقيقية من Apple (من الموقع الرسمي).
- **التحديثات**: عند إصدار جديد، انقل الملف القديم إلى `history/versions/`.

## 6. مثال على Pull Request

```
Title: Add macOS 27.2.1 details to current-version/

Body:
- Added macos-27-golden-gate.md with full feature list
- Updated history/timeline with new row
- Created features/apple-intelligence.md
- Fixed typo in current-version (motion accessibility)
```

---

## 🔗 مراجع

- دليل المساهمة: https://github.com/<your-user>/macos-complete-documentation/blob/main/CONTRIBUTING.md
- دفتر العمل: https://github.com/<your-user>/macos-complete-documentation/issues

---

*آخر تحديث: 28 نوفمبر 2026*