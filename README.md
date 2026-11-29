# توثيق macOS الكامل — من البداية إلى macOS 27.2.1 Golden Gate

> **مشروع مفتوح المصدر** يوثق نظام macOS منذ أول إصدار (1984) حتى الإصدار الأحدث (macOS 27.2.1 Golden Gate، نوفمبر 2026)، ليكون مرجعاً شاملاً للمطورين والمصممين — خصوصاً من يريد بناء ثيم أو توزيعة لينكس تحاكي macOS بدقة متناهية (الشكل، السلاسة، التجربة).

## 🎯 الهدف

| ماذا يقدم هذا التوثيق؟ | لمن؟ |
|---|---|
| **التاريخ الكامل** — كل إصدار رئيسي/ثانوي، تواريخ، أسماء رمزية، تغييرات جوهرية | الباحثون، المؤرخون التقنيون |
| **المعمارية الحالية** — كيف يعمل النظام الآن، المعمارية، الواجهة، التفاصيل التقنية | مطورو الأنظمة، مهندسو الكيرنل |
| **إنتاج قابل للتطبيق** — توثيق يُستخدم لبناء ثيم أو توزيعة لينكس تحاكي macOS | المصممون، المطورون، الباحثون |
| **آلية التحديث المستمر** — كيفية إضافة إصدار جديد وتحديث السجل تلقائيًا | المساهمون، مديرو المشاريع |

## 📂 هيكل المستودع

```
docs/
├── README.md                      ← هذا الملف (يحتوي على إرشادات النشر)
├── specs/
│   └── 2026-11-28-macos-27-golden-gate-design-doc.md
├── history/
│   └── macos-version-timeline.md
├── current-version/
│   ├── macos-27-golden-gate.md   ← تفاصيل الإصدار (مع صور)
│   ├── system-overview.md        ← نظرة عامة شاملة (معمارية، تقنيات، أمان، أداء)
│   ├── architecture.md           ← معمارية النظام (kernel، ذاكرة، تخزين، شبكة، UI)
│   └── platform-security.md      ← أمان المنصة (Secure Enclave، TCC، FileVault، PCC، CVEs)
├── features/
│   ├── apple-intelligence.md     ← Apple Intelligence (مع صور)
│   ├── siri-ai.md
│   └── visual-intelligence.md
├── ui-design/
│   ├── liquid-glass.md           ← Liquid Glass (مع صور)
│   ├── icons-typography.md
│   ├── motion-accessibility.md
│   └── linux-reference.md        ← مرجع محاكاة تجربة macOS على لينكس
├── upgrades-maintenance/
│   ├── compatibility.md
│   ├── update-channels.md
│   └── security-updates.md
└── github-publish/
    ├── repo-structure.md
    ├── ci-cd-workflows.md
    └── contribution-guide.md
```

## 🚀 البدء السريع

```bash
# 1. انسخ المحتوى المحلي إلى مستودع GitHub جديد (مستوى فارغ)
# 2. أضف ملفاتك المحلية إلى المستودع
# 3. قم بدفع الكود إلى GitHub

# مثال على رفع الكود إلى GitHub:
git remote add origin https://github.com/username/macos-complete-documentation.git
git push -u origin main
```

## 📂 هيكل الملفات الرئيسي

| القسم | الملف | الوصف |
|---|---|---|
| `docs/specs/` | `2026-11-28-macos-27-golden-gate-design-doc.md` | وثيقة التصميم المعتمدة (per superpowers:brainstorming) |
| `docs/history/` | `macos-version-timeline.md` | الجدول الزمني للإصدارات |
| `docs/current-version/` | `macos-27-golden-gate.md` | تفاصيل الإصدار الحالي (macOS 27.2.1) مع صور |
| `docs/current-version/` | `system-overview.md` | نظرة عامة شاملة — معمارية، تقنيات، أمان، أداء |
| `docs/current-version/` | `architecture.md` | معمارية النظام — kernel، ذاكرة، تخزين، شبكة، UI |
| `docs/current-version/` | `platform-security.md` | أمان المنصة — Secure Enclave، TCC، FileVault، PCC، CVEs |
| `docs/features/` | apple-intelligence.md، siri-ai.md، visual-intelligence.md | ميزات Apple Intelligence، Siri AI، Visual Intelligence |
| `docs/ui-design/` | liquid-glass.md، icons-typography.md، motion-accessibility.md، linux-reference.md | تصميم الواجهة: Liquid Glass، الأيقونات، الخطوط، الحركة، مرجع محاكاة لينكس |
| `docs/upgrades-maintenance/` | compatibility.md، update-channels.md، security-updates.md | التوافق، قنوات التحديث، الأمان |
| `docs/github-publish/` | repo-structure.md، ci-cd-workflows.md، contribution-guide.md | دليل النشر على GitHub، CI/CD، إرشادات المساهمة |

## 🚀 كيفية نشر التوثيق على GitHub

1. **إنشاء مستودع جديد** على GitHub (مستوى فارغ).
2. **نسخ الكود المحلي** إلى هذا المستودع:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: macOS complete documentation"
3. **أضف رابطًا محليًا**:
   ```bash
   git remote add origin https://github.com/username/macos-complete-documentation.git
   ```
4. **ادفع الكود**:
   ```bash
   git push -u origin main
   ```

## 📜 الترخيص

- **النصوص**: مرخصة تحت **MIT License** (ملف `LICENSE`).
- **المحتوى المرتبط بـ Apple**: يبقى ملكًا لشركة Apple Inc. ويُستخدم هنا لأغراض توثيق تعليمية فقط.

## 🤝 المساهمة

نرحب بالمساهمات! راجع [`CONTRIBUTING.md`](CONTRIBUTING.md) لتعليمات المساهمة.

## 🔗 مراجع

- صفحة macOS الرسمية: https://www.apple.com/os/macos/
- ملاحظات تحديث macOS: https://support.apple.com/guide/macos-help/whats-new-in-macos-27-apd07d671600/mac
- قائمة الإصدارات: https://www.macworld.com/article/672681/list-of-all-macos-versions-including-the-latest-macos.html

---

*آخر تحديث: 28 نوفمبر 2026 — متوافق مع macOS 27.2.1 Golden Gate (البناء 26B131)*