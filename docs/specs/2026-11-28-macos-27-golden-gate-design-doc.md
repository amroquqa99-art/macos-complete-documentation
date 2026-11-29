# وثيقة التصميم — macOS 27 Golden Gate (27.2.1) — 28 نوفمبر 2026

> تم إنشاء هذه الوثيقة وفقاً لإطار `superpowers/brainstorming` — التخطيط قبل البناء.

## النية والغرض (Intent)

بناء توثيق شامل ومفصل لنظام macOS من إصدار أول (Mac OS 1.0، 1984) حتى الإصدار الأحدث (macOS 27.2.1 Golden Gate، نوفمبر 2026)، ويشمل:

1. **التاريخ**: كل إصدار رئيسي وثانوي، تواريخ الإطلاق، الأسماء الرمزية، ميزات بارزة.
2. **الوضع الحالي**: كيف يعمل النظام الآن، المعمارية، الواجهة، التفاصيل التقنية.
3. **إنتاج قابل للتطبيق**: توثيق وثائقي يستخدمه أي شخص لبناء ثيم أو توزيعة لينكس تحاكي macOS.

## الأهداف (Goals)

- توفير مرجع كامل للنظام الحالي (macOS 27.2.1) مع تفاصيل تقنية ووظيفية.
- توثيق تاريخي دقيق مع ترابط منطقي بين الميزات القديمة والحديثة.
- وثائق قابلة للاستخدام كمرجع لبناء ثيم لينكس (مطابق للأحدث بنفس السلاسة والجمال).
- آلية مستمرة للتحديث عند كل تحديث جديد للماك.

## غير الأهداف (Non-Goals)

- لا نكتب نصاً برمجياً أو أكمل تطبيقات جديدة؛ الهدف وثيقة توثيقية فقط.
- لا نكرر نصاً لغوياً غير مفيداً؛ الركيزة هي الفائدة العملية.
- لا نهدد سياسات الخصوصية الأمنية لشركة Apple.

## المبادئ غير المتفق عليها (Anti-Goals)

- أي تغيير في رسميات Apple سيُعتبر فشلاً.
- أي مزحة أو تبسيط مخلّ بسلاسة تجربة المستخدم.

## القيود (Constraints)

- **المنصة**: Markdown (GFM) كأداة نشر أساسية؛ موقع توثيق عبر MkDocs/Docusaurus اختياري.
- **اللغة**: العربية الأساسية + المصطلحات التقنية الإنجليزية (كما هو شائع في مجتمع الأنظمة العربية).
- **المراجع**: المصادر الرسمية أولاً ثم مواقع موثوقة ثانياً.
- **الموارد**: يتطلب إعداد CI/CD (GitHub Actions) لفحص الروابط والإصدارات.
- **الوقت**: تحديث مستمر ليس يومياً بل عند كل إصدار جديد.

## الجوانب (Approaches)

### 1. هيكل الوثائق المرصودة (Docs-as-Code)
- ملفات قصيرة مركزية + دليل إعداد MkDocs/Docusaurus للعرض المرئي.
- ملفات مقسمة حسب المواضيع بدلاً من مستند واحد ضخم (سهولة الصيانة/التحديث).

### 2. مركزية السجل الزمني
- تدفق زمني واحد (مصفوفة إصدارات) بدلاً من تفصيل لكل إصدار في مكان منفصل ثم ربطه.

### 3. قوالب مستقبلية (Future-proofing)
- قالب لإصدار جديد: `current-version/` ← ترحيل إلى `history/versions/`.

## القرار المعتمد (Decisions)

- يستخدم المشروع تنسيق **Markdown** كأساس للنشر على GitHub.
- التحديثات الدورية: عند إعلان Apple كل سبتمبر/أكتوبر (الإصدار الرئيسي) وعند الصدور الفرعية (Security/Rapid Security Response).
- النشر: GitHub Repository → GitHub Pages (اختياري).

## ما تبقى للبناء (What's left)

- إعداد ملفات التفاصيل الفرعية (history/current/features/ui/upgrades/github).
- إعداد GitHub Actions وGitHub Pages.
- مراجعة الأجزاء مع مختبر بناء (builder check) — يُنفذ عبر subagent.

---

## الملخص الفني — macOS 27.2.1 (إلى اعتماد البحث)

| البند | التفاصيل |
|---|---|
| الإصدار | macOS 27.2.1 Golden Gate |
| تاريخ الإطلاق | 14 سبتمبر 2026 (الإصدار الرئيسي) |
| تاريخ أحدث التحديث | 9 نوفمبر 2026 (27.2.1 — تحديث أمان) |
| الاسم الرمزي (Code Name) | Honeycrisp & Fizz |
| المعمارية | Darwin 25.x |
| واجهة المستخدم | Liquid Glass مُحسّن + شريط تخصيص التباين (slider) |
| الشريحة (Chip) | Apple Silicon فقط (توقف دعم Intel) |
| المميزات الرئيسية | Siri AI، Apple Intelligence، Visual Intelligence، تصميم مُحسّن، أداء أسرع |
| دعم الأجهزة المدعومة | MacBook Neo 2026، MacBook Air AS 2020+، MacBook Pro AS 2020+، iMac AS 2021+، Mac mini AS 2020+، Mac Studio 2022+، Mac Pro AS 2023+ |

## ملخصات الميزات الرئيسية لمقارنة الإصدارات

| الإصدار | تاريخ الإطلاق | ميزات بارزة | دعم Intel |
|---|---|---|---|
| Mac OS 1.0 | 24 يناير 1984 | Macintosh المبكرة، Finder | — |
| OS X Cheetah 10.0 | 22 سبتمبر 2001 | إعادة التصميم الكامل | — |
| OS X Tiger 10.4 | 29 أبريل 2005 | Spotlight | — |
| Mac OS X Leopard 10.5 | 26 أكتوبر 2007 | Time Machine | — |
| Mac OS X Snow Leopard 10.6 | 28 سبتمبر 2009 | تخفيف الأداء | — |
| Mac OS X Lion 10.7 | 14 يوليو 2011 | Mission Control، Full Screen | — |
| OS X Mountain Lion 10.8 | 25 يوليو 2012 | Notification Center | — |
| OS X Mavericks 10.9 | 22 أكتوبر 2013 | ‫App Nap | — |
| OS X Yosemite 10.10 | 25 أكتوبر 2014 | زيادة الوضوح، UI | — |
| OS X El Capitan 10.11 | 1 سبتمبر 2015 | حماية الذاكرة الإضافية | — |
| OS X Sierra 10.12 | 7 سبتمبر 2016 | Auto Save، iCloud | — |
| OS X High Sierra 10.13 | 12 سبتمبر 2017 | محرك HFS+, APFS | — |
| macOS Mojave 10.14 | 7 سبتمبر 2018 | Dark Mode | — |
| macOS Catalina 10.15 | 19 أكتوبر 2019 | توقيف دعم 32-bit | — |
| macOS Big Sur 11 | 12 نوفمبر 2020 | عودة النظام إلى Aqua | ✅ |
| macOS Monterey 12 | 18 سبتمبر 2021 | Universal Control، Stage Manager | ✅ |
| macOS Ventura 13 | 13 أكتوبر 2022 | Stage Manager، System Settings | ✅ |
| macOS Sonoma 14 | 5 سبتمبر 2023 | Desktop widgets، Game Mode | ✅ |
| macOS Sequoia 15 | 16 سبتمبر 2024 | Apple Intelligence، Passwords app | ✅ |
| macOS Tahoe 26 | 15 سبتمبر 2025 | **Liquid Glass** (تغيير التصميم)، Widgets، iPhone Mirroring | ✅ |
| **macOS Golden Gate 27** | **14 سبتمبر 2026** | **Siri AI، Visual Intelligence، Liquid Glass مُحسّن، أداء أسرع** | ❌ (Apple Silicon فقط) |

---

## خطة التنفيذ (إلى اعتماد الوثيقة)

1. ✅ تنفيذ وثائق التصميم (هذه الوثيقة).
2. ⬜ تفاصيل `history/` — جدول زمني موثق.
3. ⬜ تفاصيل `current-version/` — macOS 27.2.1.
4. ⬜ تفاصيل `features/` — Apple Intelligence / Siri AI / Visual Intelligence.
5. ⬜ تفاصيل `ui-design/` — Liquid Glass / الخطوط/الأيقونات/الحركة.
6. ⬜ تفاصيل `upgrades-maintenance/` — التوافق/الترقية/الأمان.
7. ⬜ تفاصيل `github-publish/` — هيكل المستودع/CI/CD/المساهمة.
8. ⬜ إنشاء `CHANGELOG.md` و`LICENSE` و`CONTRIBUTING.md`.
9. ⬜ رفع المستودع على GitHub وفعّال GitHub Pages.
10. ⬜ إعداد GitHub Action أسبوعي للمراجعة التلقائية.

---

*تم إنشاء هذه الوثيقة: 28 نوفمبر 2026*
*المصدر: apple.com، developer.apple.com، support.apple.com، Macworld، MacRumors، 9to5Mac، The Verge، Ars Technica، Wikipedia*
