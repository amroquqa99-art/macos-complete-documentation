# الأيقونات والخطوط (Icons & Typography)

> دليل شامل للأيقونات، الخطوط (SF Pro)، وأسلوب الخطوط في macOS 27 Golden Gate.

## 1. الخط النظامي (System Font — SF Pro)

- **الاسم**: San Francisco (SF Pro)
- **الأحرف الرقمية**: تُصمم ديناميكياً لتتناسب مع حجم وعرض وارتفاع كل رقم (numeral) لتناسب المشهد.
- **الوزن**: متغير (Light, Medium, Bold) يُستخدم لضبط حجم الحروف.
- **الاستخدام**: العناوين، عناوين الواجهات، النصوص على الشاشة، ملاحظات النظام.

## 2. الأيقونات (Icons)

### 2.1 ألوان الأيقونات
- **ألوان عادية** (Standard): الألوان الأصلية.
- **تظليل لوني** (Color Tint): ألوان مخصصة.
- **إضاءة/ظلام** (Light/Dark Appearance): تغيير لون الخلفية خلف الأيقونة.
- **تدرج الألوان** (Gradient Icons): ألوان متدرجة.

### 2.2 ألوان الأيقونات في Liquid Glass
- عند وضع الأيقونات فوق Liquid Glass، يتم تطبيق **NSGlassEffectView** بحيث تظهر الأيقونة كطبقة رقيقة فوق المحتوى.
- **لا يجب دمج Liquid Glass مع الأيقونات** مباشرة؛ استخدم fills أو transparency للطبقات العلوية.

### 2.3 تخصيص الأيقونات
- **Symbols**: أيقونات Symbols (مثل 📧، 📅).
- **Emoji**: إضافة رموز إيموجي (colorful new light/dark tints).
- **Colors**: اختيار لون الأيقونة من مجموعة ألوان محددة.

## 3. تصميم الأيقونات

| الميزة | الوصف |
|---|---|
| **شكل الدائري** | الأيقونات دائرية في macOS 27. |
| **التدرج اللوني** | يمكن أن يكون لون الأيقونة يتغير حسب الخلفية (Adaptive). |
| **التباين** | تضمين ظلال (shadows) حول الأيقونات لتحسين التمييز. |

## 4. مواصفات الملف (File Specs)

- الأيقونات: `.svg` أو `.ai` أو `.eps`.
- الخطوط: `.ttf` لـ SF Pro.
- الألوان: `CMSVAR` أو `CFColor`.

---

## 5. المراجع

- Human Interface Guidelines — Icons: https://developer.apple.com/design/human-interface-guidelines/icons/
- SF Pro Display: https://developer.apple.com/fonts/sfpro/

---

*آخر تحديث: 28 نوفمبر 2026*