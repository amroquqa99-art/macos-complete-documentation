# توثيق macOS الكامل — من البداية إلى macOS 27 Golden Gate

> **مشروع مفتوح المصدر** يوثق نظام macOS منذ أول إصدار (1984) حتى أحدث إصدار macOS 27 Golden Gate (27.2.1، نوفمبر 2026)، ليكون مرجعاً شاملاً للمطورين والمصممين — خصوصاً من يريد بناء ثيم/توزيعة لينكس تحاكي macOS بدقة متناهية (الشكل، السلاسة، التجربة).

---

## 🎯 الهدف

| ماذا يقدم هذا التوثيق؟ | لمن؟ |
|---|---|
| **التاريخ الكامل** — كل إصدار رئيسي/ثانوي، تواريخ، أسماء رمزية، تغييرات جوهرية | الباحثون، المؤرخون التقنيون |
| **المعمارية الحالية** — Darwin، Apple Silicon، إدارة الذاكرة، النواة، نظام الملفات APFS | مطورو الأنظمة، مهندسو الكيرنل |
| **نظام التصميم** — Liquid Glass، الأيقونات، الخطوط، الحركة، إمكانية الوصول | مصممو UI/UX، مطورو الثيمات |
| **الميزات الذكية** — Siri AI، Apple Intelligence، Visual Intelligence، كتابة بمساعدة Siri | مطورو التطبيقات، باحثو AI |
| **دليل الترقية والصيانة** — التوافق، قنوات التحديث، الأمان | مديرو الأنظمة، المستخدمون المتقدمون |
| **آلية التحديث المستمرة** — كيفية إضافة إصدار جديد، سير عمل GitHub Actions | المساهمون في المشروع |

---

## 📂 هيكل المستودع

```
docs/
├── README.md                      ← هذا الملف
├── specs/
│   └── 2026-11-28-macos-27-golden-gate-design-doc.md
├── history/
│   └── macos-version-timeline.md
├── current-version/
│   ├── macos-27-golden-gate.md
│   ├── system-overview.md
│   ├── architecture.md
│   └── platform-security.md
├── features/
│   ├── apple-intelligence.md
│   ├── siri-ai.md
│   └── visual-intelligence.md
├── ui-design/
│   ├── liquid-glass.md
│   ├── icons-typography.md
│   ├── motion-accessibility.md
│   └── linux-reference.md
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

tools/                              ← أدوات التحقق الآلي وتوليد الوثائق
```

---

## 🚀 البدء السريع

```bash
# استنساخ المستودع (بعد رفعه على GitHub)
git clone https://github.com/amroquqa99-art/macos-complete-documentation.git
cd macos-complete-documentation

# عرض الملفات محلياً
# يمكن استخدام أي عارض Markdown (VS Code، Obsidian، GitHub Pages، mkdocs، docusaurus)
```

### عرض كـ موقع توثيق (اختياري)

```bash
# باستخدام mkdocs (سهل وسريع)
pip install mkdocs mkdocs-material
mkdocs serve

# أو Docusaurus (أكثر تخصيصاً)
npx create-docusaurus@latest website classic
cd website && npm run start
```

---

## 📋 محتويات التوثيق الرئيسية

| قسم | ملف | وصف مختصر |
|---|---|---|
| **المواصفات والتصميم** | `specs/2026-11-28-macos-27-golden-gate-design-doc.md` | وثيقة التصميم المعتمدة (per superpowers:brainstorming) |
| **الجدول الزمني للإصدارات** | `history/macos-version-timeline.md` | من System 1.0 (1984) إلى macOS 27.2.1 — تواريخ، أسماء، ميزات بارزة |
| **الإصدار الحالي بالتفصيل** | `current-version/macos-27-golden-gate.md` | macOS 27 Golden Gate 27.2.1 — ميزات، توافق، تغييرات عن Tahoe (مع صور) |
| **نظرة عامة شاملة** | `current-version/system-overview.md` | معمارية، تقنيات، أمان، أداء، توافق — everything |
| **معمارية النظام** | `current-version/architecture.md` | kernel، ذاكرة، تخزين، شبكة، UI، app lifecycle |
| **أمان المنصة** | `current-version/platform-security.md` | Secure Enclave، TCC، FileVault، PCC، CVEs 2026، MDM |
| **Apple Intelligence و Siri AI** | `features/apple-intelligence.md`, `features/siri-ai.md` | كيف يعملان، APIs، خصوصية، حدود الاستخدام (مع صور) |
| **Visual Intelligence** | `features/visual-intelligence.md` | التقاط الشاشة، تحليل المحتوى، إجراءات سياقية |
| **Liquid Glass — مادة التصميم** | `ui-design/liquid-glass.md` | Lensing، المتغيرات (Regular/Clear)، شريط التخصيص، إمكانية الوصول (مع صور) |
| **الأيقونات، الخطوط، الحركة** | `ui-design/icons-typography.md` | SF Pro، SF Symbols، زوايا النوافذ، الظلال، إعدادات الحركة |
| **مرجع محاكاة لينكس** | `ui-design/linux-reference.md` | خريطة سطح المكتب، مسار تصميم واختبار، أصول للتوزيع |
| **إمكانية الوصول** | `ui-design/motion-accessibility.md` | تقليل الشفافية، زيادة التباين، تقليل الحركة، VoiceOver |
| **التوافق والترقية** | `upgrades-maintenance/compatibility.md` | Apple Silicon فقط، قائمة الأجهزة المدعومة، مسارات الترقية |
| **قنوات التحديث** | `upgrades-maintenance/update-channels.md` | System Settings، beta، Rapid Security Response |
| **تحديثات الأمان** | `upgrades-maintenance/security-updates.md` | سجل التصحيحات، CVE، جدول الإصدارات |
| **نشر على GitHub** | `github-publish/repo-structure.md` | هيكل المجلدات، التسمية، README، تراخيص |
| **CI/CD** | `github-publish/ci-cd-workflows.md` | GitHub Actions لإنشاء Changelog، فحص الروابط، نشر Pages |
| **دليل المساهمة** | `github-publish/contribution-guide.md` | كيفية إضافة إصدار جديد، تنسيق، مراجعة |
| **مصادر الوسائط والتحقق** | `assets/SOURCES.md` | جدول عربي: مصدر كل صورة ورخصتها وبصمتها وطريقة التحقق منها |
| **بيان الوسائط (آلي)** | `assets/SOURCES.json` | نفس البيانات بصيغة قابلة للقراءة آلياً، تقرأها أداة التحقق |
| **معرض الوسائط** | `media/README.md` | كل الصور والفيديوهات في صفحة واحدة، بمسارات نسبية |

---

## 📸 الوسائط — قاعدة المسارات

**كل صورة داخل التوثيق تُشارَك بمسار نسبي محلي**، لا برابط خارجي:

```
docs/<القسم>/<الملف>.md   →   ../assets/<القسم>/<الملف>
```

| القسم | ما يحتويه | العدد |
|---|---|---|
| `assets/history/` | لقطات شاشة لكل إصدارات macOS (Wikimedia) | 26 |
| `assets/current/` | صور Apple الرسمية للإصدار الحالي macOS 27 | 10 |
| `assets/features/` | صور Apple Intelligence و macOS Tahoe 26 (Newsroom) | 11 |
| `assets/videos/` | صور مصغّرة لفيديوهات WWDC (Apple Developer) | 20 |

**الروابط الخارجية مسموحة في مكانين فقط:** جدول مصادر الصور (استشهاد)،
وروابط صفحات فيديوهات WWDC. أما الصور نفسها فداخل المستودع حصراً.

**التحقق الآلي:**

```bash
python3 tools/verify_media.py    # تطابق البصمات + كل مرجع صورة نسبي ويوجد
python3 -m unittest discover -s tools -p 'test_*.py' -v
python3 tools/link_checker.py    # فحص الروابط الخارجية
```

> كل عنصر موثّق بمصدره ورخصته وطريقة التحقق منه في
> [`assets/SOURCES.md`](assets/SOURCES.md) — والتوثيق لا يقبل صورة بلا مصدر
> قابل للتحقق.

---

## 🔄 آلية التحديث مع كل إصدار macOS جديد

1. **عند إعلان Apple لإصدار جديد** (WWDC أو إصدار رسمي):
   - إضافة ملف جديد في `current-version/` (مثل `macos-28-<name>.md`)
   - تحديث `history/macos-version-timeline.md` بإضافة الصف الجديد
   - تحديث `upgrades-maintenance/compatibility.md` بقائمة الأجهزة الجديدة
   - تشغيل GitHub Action `generate-changelog` لتحديث `CHANGELOG.md` تلقائياً

2. **سير عمل GitHub Actions المقترح** (انظر `github-publish/ci-cd-workflows.md`):
   - `on: schedule` أسبوعي → يفحص صفحة Apple الرسمية / RSS للتحديثات
   - `on: workflow_dispatch` يدوي → للمساهمين لإضافة إصدار
   - ينشئ PR تلقائياً مع التغييرات المقترحة للمراجعة

3. **إصدار رئيسي جديد** (مثل macOS 28):
   - نقل محتويات `current-version/` إلى `history/versions/macos-27-golden-gate/`
   - إنشاء `current-version/macos-28-<name>.md` جديد
   - تحديث `README.md` بالإصدار الأحدث

---

## 📦 متطلبات المساهمة

- **اللغة**: العربية (الرئيسية) + المصطلحات التقنية بالإنجليزية
- **التنسيق**: Markdown (GFM) مع جداول، قوائم، روابط داخلية
- **المراجع**: روابط رسمية (Apple.com، support.apple.com، developer.apple.com) + مصادر موثوقة (Ars Technica، MacRumors، 9to5Mac، Macworld، The Verge)
- **الصور/الرسوم**: تُنزَّل **داخل المستودع** إلى `assets/<القسم>/` وتُسجَّل في `assets/SOURCES.json` (المصدر، SHA-256، وSHA-1 لصور Wikimedia، الأبعاد، الرخصة، طريقة التحقق) — ثم تُشارَك بمسار نسبي فقط
- **الترخيص**: MIT License (للنصوص) — صور Apple تبقى © Apple Inc.، ولقطات Wikipedia تبقى «استخدام عادل» (Fair use) كما توثّقها ويكيميديا

---

## 📄 الترخيص

هذا المشروع مرخص تحت **MIT License** — راجع ملف `LICENSE` للتفاصيل.
محتوى Apple (أسماء، لقطات شاشة، أيقونات) يظل ملكاً لشركة Apple Inc. ويستخدم هنا لأغراض التوثيق التعليمي فقط، ولقطات Wikipedia ملفات «استخدام عادل» (Fair use) كما توثّقها ويكيميديا نفسها. رابط صفحة المصدر لكل صورة في [`assets/SOURCES.md`](assets/SOURCES.md).

---

## 🤝 المساهمة

نرحب بالمساهمات! راجع [`github-publish/contribution-guide.md`](github-publish/contribution-guide.md) للبدء.
لأي استفسار أو اقتراح، افتح [Issue](https://github.com/amroquqa99-art/macos-complete-documentation/issues).

---

## 🔗 روابط مرجعية سريعة

| مورد | رابط |
|---|---|
| صفحة macOS الرسمية | https://www.apple.com/os/macos/ |
| ملاحظات إصدار macOS 27 | https://support.apple.com/en-us/127257 |
| توافق الأجهزة | https://support.apple.com/en-us/127257#compatibility |
| Apple Intelligence | https://www.apple.com/apple-intelligence/ |
| Liquid Glass (مطورين) | https://developer.apple.com/videos/play/wwdc2025/219/ |
| دليل Human Interface Guidelines | https://developer.apple.com/design/human-interface-guidelines/ |

---

*آخر تحديث: 28 نوفمبر 2026 — يتوافق مع macOS 27.2.1 Golden Gate*
