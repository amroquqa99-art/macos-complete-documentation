# توثيق macOS الكامل — من البداية إلى macOS 27.2.1 Golden Gate

> **مشروع مفتوح المصدر** يوثق نظام macOS منذ أول إصدار (1984) حتى الإصدار الأحدث (macOS 27.2.1 Golden Gate، نوفمبر 2026)، ليكون مرجعاً شاملاً للمطورين والمصممين — خصوصاً من يريد بناء ثيم أو توزيعة لينكس تحاكي macOS بدقة متناهية (الشكل، السلاسة، التجربة).

> 📸 **كل الصور المعروضة في هذا التوثيق مخزّنة داخل المستودع نفسه** تحت
> `docs/assets/` — لا صور "مستضافة خارجياً" قد تتعطّل. كل صورة موثّقة بمصدرها
> ورخصتها وبصمتها الرقمية وطريقة التحقق منها في
> [`docs/assets/SOURCES.md`](docs/assets/SOURCES.md).

**[macOS Complete Engineering Atlas](macOS-Engineering-Atlas/00_START_HERE.md)** — المواصفات الهندسية ثنائية اللغة، وسجل الأدلة، وفهرس المكونات، وطبقة إعادة التنفيذ على Linux.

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
├── assets/                         ← كل الصور مخزّنة داخل المستودع
│   ├── history/                    ← 26 لقطة شاشة تاريخية (System 7.6.1 → macOS 27)
│   ├── current/                    ← 10 صور رسمية للإصدار الحالي (Apple)
│   ├── features/                   ← 11 صورة Apple Intelligence و macOS Tahoe 26
│   ├── videos/                     ← 20 صورة مصغّرة لفيديوهات WWDC
│   ├── SOURCES.md                  ← جدول المصادر والتحقق (عربي)
│   └── SOURCES.json                ← النسخة الآلية من نفس البيانات
├── media/
│   └── README.md                   ← معرض كل الوسائط في صفحة واحدة
└── github-publish/
    ├── repo-structure.md
    ├── ci-cd-workflows.md
    └── contribution-guide.md

tools/                              ← أدوات التحقق الآلي
├── verify_media.py                 ← يتأكد أن كل صورة موجودة ومطابقة وأن كل مرجع نسبي
├── link_checker.py                 ← يفحص الروابط الخارجية وروابط التحويل
├── generate_sources_md.py          ← يولّد SOURCES.md من البيان
├── generate_media_gallery.py       ← يولّد docs/media/README.md
├── asset_order.py                  ← الترتيب الزمني للإصدارات
└── test_*.py                       ← اختبارات وحدة لكل أداة

.github/workflows/verify-media.yml  ← CI يشغّل التحقق في كل push و PR
CHANGELOG.md                        ← سجل التغييرات
CONTRIBUTING.md                     ← دليل المساهمة
LICENSE                             ← رخصة MIT (للنصوص)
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
| `docs/assets/` | SOURCES.md، SOURCES.json | مصادر كل صورة ورخصتها وطريقة التحقق منها |
| `docs/media/` | README.md | معرض الوسائط الكامل (صور + فيديوهات WWDC) |
| `docs/github-publish/` | repo-structure.md، ci-cd-workflows.md، contribution-guide.md | دليل النشر على GitHub، CI/CD، إرشادات المساهمة |
| `tools/` | verify_media.py، link_checker.py، generate_sources_md.py، generate_media_gallery.py، asset_order.py | أدوات التحقق الآلي وتوليد الوثائق |
| `.github/workflows/` | verify-media.yml | خط CI يشغّل التحقق في كل push و PR |
| — | `CHANGELOG.md`، `CONTRIBUTING.md`، `LICENSE` | سجل التغييرات، دليل المساهمة، الرخصة |

## 📸 الوسائط والتحقق

| المورد | العدد | المصدر | طريقة التحقق |
|---|---|---|---|
| لقطات التاريخ | 26 | Wikimedia / Wikipedia | **SHA-1** مطابق لقيمة `imageinfo` API + الأبعاد + caption المقال |
| صور الإصدار الحالي | 10 | Apple — `apple.com/os/macos/` | HTTP 200 + `image/*` + أبعاد + مسار الأصل في HTML Apple + `alt` الأصلي |
| صور الميزات | 11 | Apple — Newsroom (Tahoe 26) | HTTP 200 + `image/*` + أبعاد + اسم الملف في HTML المقال |
| صور مصغّرة لفيديوهات WWDC | 20 | Apple Developer | HTTP 200 + أبعاد + عنوان الجلسة مطابق + المدة من قائمتين مستقلتين |

**جدول التفاصيل الكامل**: [`docs/assets/SOURCES.md`](docs/assets/SOURCES.md) ·
**معرض الوسائط**: [`docs/media/README.md`](docs/media/README.md)

### كيف تتحقق محلياً؟

```bash
# 1) تطابق البصمات والأبعاد + سلامة كل مرجع صورة في التوثيق
python3 tools/verify_media.py

# 2) اختبارات وحدة لكل الأدوات
python3 -m unittest discover -s tools -p 'test_*.py' -v

# 3) فحص كل الروابط الخارجية (روابط ميتة أو تحويل غير متوقع)
python3 tools/link_checker.py

# 4) إعادة توليد وثيقة المصادر ومعرض الوسائط بعد أي إضافة
python3 tools/generate_sources_md.py
python3 tools/generate_media_gallery.py
```

> **لماذا لا تُنزَّل الفيديوهات؟** حدّ GitHub المجاني للوسائط 10 ميغابايت
> للملف، وملفات WWDC الرسمية مقيسة عند 45–235 ميغابايت؛ كما أن GitHub
> يقتطع وسم `<video>` من Markdown. لذلك نخزّن **الصورة المصغّرة** محلياً
> ونضع رابط صفحة الجلسة الرسمية بجوارها. التفاصيل في
> [`docs/media/README.md`](docs/media/README.md).

## 🔄 كيف تُحدَّث التوثيق عند صدور إصدار جديد من macOS؟

1. **أنشئ** `docs/current-version/macos-<NN>-<name>.md`، وانقل الملف السابق
   إلى `docs/history/versions/`.
2. **حدّث** `docs/history/macos-version-timeline.md` — أضف الإصدار الجديد
   وصورته بالترتيب الزمني.
3. **نزّل** الصور الجديدة إلى `docs/assets/current/` وسجّلها في
   `docs/assets/parts/<part>.json` (المصدر، SHA-256، الأبعاد، الرخصة،
   طريقة التحقق) — أو أضف إدخالاً مباشرة في `docs/assets/SOURCES.json`.
4. **أعد التوليد**: `python3 tools/generate_sources_md.py` و
   `python3 tools/generate_media_gallery.py`، ثم `python3 tools/merge_manifest.py`
   أو ادمج الأجزاء يدوياً في `SOURCES.json`.
5. **حدّث** أرقام البناء و CVEs من Apple Support و Security Guide في
   `docs/upgrades-maintenance/security-updates.md`، وأرقام البناء في
   `docs/current-version/system-overview.md`.
6. **حدّث** `CHANGELOG.md`، ثم شغّل أدوات التحقق الثلاث، ثم افتح PR.

## 🚀 كيفية نشر التوثيق على GitHub

1. **إنشاء مستودع جديد** على GitHub (مستوى فارغ).
2. **نسخ الكود المحلي** إلى هذا المستودع:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: macOS complete documentation"
   ```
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
- **صور Apple**: تبقى © Apple Inc.، وتُستخدم هنا لأغراض توثيقية وتعليمية مع نسبة العمل — رابط صفحة المصدر لكل صورة في [`docs/assets/SOURCES.md`](docs/assets/SOURCES.md).
- **لقطات Wikipedia**: ملفات «استخدام عادل» (Fair use) كما توثّقها ويكيميديا نفسها — رابط صفحة الملف الأصلي لكل لقطة في [`docs/assets/SOURCES.md`](docs/assets/SOURCES.md).

## 🤝 المساهمة

نرحب بالمساهمات! راجع [`CONTRIBUTING.md`](CONTRIBUTING.md) لتعليمات المساهمة.

## 🔗 مراجع

- صفحة macOS الرسمية: https://www.apple.com/os/macos/
- ملاحظات تحديث macOS: https://support.apple.com/guide/macos-help/whats-new-in-macos-27-apd07d671600/mac
- قائمة الإصدارات: https://www.macworld.com/article/672681/list-of-all-macos-versions-including-the-latest-macos.html

---

*آخر تحديث: 28 نوفمبر 2026 — متوافق مع macOS 27.2.1 Golden Gate (البناء 26B131)*
