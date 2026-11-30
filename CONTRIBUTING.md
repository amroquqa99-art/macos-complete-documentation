# دليل المساهمة (CONTRIBUTING)

## 1. نظرة عامة على المشروع

هذا المستودع يجمع **توثيقاً عربياً شاملاً لنظام macOS** من System 1.0 سنة 1984 حتى أحدث إصدارات macOS. الهدف أن يجد القارئ العربي مرجعاً واحداً موثوقاً يشرح:

- تاريخ النظام عبر أجياله (System, Mac OS, Mac OS X, macOS).
- المعمارية الداخلية والتقنيات (Objective-C/Swift, Metal, Rosetta 2, Secure Enclave، إلخ).
- التصميم والواجهة (Aqua, Liquid Glass)، والذكاء الاصطناعي (Siri, Apple Intelligence, Visual Intelligence).
- الأمان والتحديثات الأمنية (Security Guide، أرقام البناء، ثغرات CVE).
- مرجعاً عملياً لبناء ثيم أو توزيعة لينكس تحاكي تجربة macOS.

مبدأ المشروع: **العربية هي اللغة الأساسية**، والمصطلحات التقنية تبقى بالإنجليزية عند الحاجة، وكل رقم إصدار أو تاريخ لازم يكون مسنوداً بمصدر رسمي.

## 2. بنية المستودع

```text
docs/
├── history/              # تاريخ macOS: الأجيال، الخط الزمني، ملفات الإصدارات القديمة
├── current-version/      # توثيق الإصدار الحالي (macOS 27.2.1 Golden Gate)
├── features/             # ميزات النظام: Siri, Apple Intelligence, Liquid Glass, Game Porting…
├── ui-design/            # تحليل تصميم الواجهة (Aqua / Liquid Glass)
├── upgrades-maintenance/ # التحديثات الأمنية، أدوات الصيانة، إدارة الإعدادات
├── github-publish/       # خطة النشر على GitHub، الفهرسة، الـ SEO، النشر الآلي
├── specs/                # مواصفات ومخططات معمارية ومراجع تقنية
├── assets/               # الوسائط المُضمَّنة: history/ current/ features/ videos/ + SOURCES
└── media/                # صفحة معرض الوسائط (فهرس صور وفيديوهات)
tools/                    # أدوات التحقق الآلية واختباراتها (Python)
```

- `docs/**/*.md`: صفحات التوثيق العربية.
- `docs/assets/`: الصور والفيديوهات محلياً داخل المستودع (بدون روابط خارجية).
- `docs/assets/SOURCES.md` و`docs/assets/SOURCES.json`: سجل المصادر والرخص والبصمات الرقمية.
- `docs/assets/parts/*.json`: أجزاء سجل المصادر التي تُدمج في `SOURCES.json`.
- `tools/verify_media.py`: أداة التحقق من الوسائط والمراجع.
- `tools/test_verify_media.py`: اختبارات وحدة للأداة أعلاه.

## 3. كيف تضيف صورة جديدة (إلزامي)

الخطوات التالية **إلزامية لأي صورة جديدة** داخل التوثيق، ولا يُقبل_commit بدونها:

1. **نزّل الصورة من مصدرها الرسمي** (Apple أو Wikimedia Commons) واحفظها بصيغة `jpg` أو `png` في:
   ```text
   docs/assets/<القسم>/<اسم-kebab-case>.jpg|png
   ```
   где `<القسم>` هو أحد: `history` أو `current` أو `features` أو `videos`. مثال:
   `docs/assets/current/macos-27-liquid-glass-settings.png`.

2. **سجّل إدخالاً في `docs/assets/SOURCES.json`** — إمّا مباشرة (إن كنت Maintainer) أو عبر ملف جزء في `docs/assets/parts/<part>.json`، بالحقول التالية:
   `file`, `label`, `source_url`, `source_page`, `sha256`, `width`, `height`, `bytes`, `license`, `verification`, `verified_on`.
   وبصمات ويكيميديا تُضاف إلى الحقول أيضاً:
   ```text
   sha1
   ```
   تُؤخذ من استعلام `action=query&prop=imageinfo` في MediaWiki API، ويجب أن يتطابق `sha1` مع بصمة الملف فعلياً.

3. **استخدم المسار النسبي في Markdown** داخل صفحات `docs/`:
   ```markdown
   ![وصف الصورة](../assets/current/macos-27-liquid-glass-settings.png)
   ```
   المسارات النسبية إلزامية: لا روابط خارجية ولا مسارات مطلقة (`/`) حتى يبقى التوثيق قابلاً للتصفح من داخل المستودع.

4. **شغّل التحقق**:
   ```bash
   python3 tools/verify_media.py
   ```
   يجب أن ينجح بلا أخطاء (matching checksums + أبعاد صحيحة + كل مرجع صورة نسبي وموجود).

5. **شغّل اختبارات الوحدة**:
   ```bash
   python3 -m unittest discover -s tools -p 'test_*.py' -v
   ```

6. **حدّث السجلات**: أضف/عدّل صف العنصر في `docs/assets/SOURCES.md` وأضف سطراً في `CHANGELOG.md` تحت قسم الإصدار الجاري (`### مضاف`).

## 4. قواعد التوثيق

- **اللغة**: العربية أساسية. المصطلحات التقنية (Apple Silicon, Secure Enclave, SwiftUI…) تبقى بالإنجليزية داخل النص العربي.
- **الدقة**: كل رقم إصدار (سنة، إصدار، رقم بناء، إصدار نظام فرعي) يجب أن يُسنَد إلى مصدر رسمي: Apple Support أو Apple Newsroom أو Apple Security Guide. أضف الرابط داخل الصفحة.
- **لا تخمّن**: إن لم تجد مصدراً رسمياً لرقم أو تاريخ أو ميزة، اذكر حرفياً **"غير متحقق منه"** بدل الاعتماد على الذاكرة أو المدونات غير الموثوقة.
- **الوحدة والتواريخ**: استخدم صيغة موحّدة (YYYY-MM-DD) في ملفات السجلات، وصيغة مقروءة في نصوص الصفحات.
- **الاتساق في المسارات**: أسماء الملفات بـ `kebab-case` English، والمجلدات بأسماء الأقسام الثابتة المذكورة أعلاه.
- **لا تُحذف أو تُستبدل صفحات موثّقة دون تسجيل سبب التغيير في `CHANGELOG.md`**.

## 5. رخص الصور وحقوق النشر

- **صور Apple**: صور الواجهات ولقطات الشاشة © Apple Inc.، تُستخدم هنا لأغراض تعليمية وتوثيقية مع **نسب العمل لأصحابها** (Apple / المصدر الأصلي) والإشارة إلى أن الحقوق محفوظة لأصحابها.
- **صور Wikipedia / Wikimedia Commons**: تُنسب إلى **صفحة الملف الأصلية**، مع ذكر الترخيص (مثل Fair Use أو رخصة حرة) في `SOURCES.md` و`SOURCES.json`.
- **لا تنشر صوراً بلا رخصة أو مصدر**: أي صورة بلا `source_url` و`license` و`verification` تُعدّ مخالفة وتُرفض من أداة `tools/verify_media.py`.
- النصوص البرمجية والوثائق في هذا المستودع تحت رخصة MIT (انظر `LICENSE`)، بينما تبقى الصور وعلامات Apple التجارية كما هي لأصحابها.

## 6. إجراء التحديث لكل إصدار جديد من macOS

عند صدور إصدار جديد (أو تحديث أمني كبير) اتّبع الخطوات التالية بالترتيب:

1. **إنشاء صفحة الإصدار الجديد**:
   ```text
   docs/current-version/macos-<NN>-<name>.md
   ```
   وانقل صفحة الإصدار السابق إلى:
   ```text
   docs/history/versions/
   ```
2. **تحديث الخط الزمني** في `docs/history/macos-version-timeline.md` بإضافة الصف الجديد وتاريخ الإصدار.
3. **إضافة الصور الجديدة** إلى `docs/assets/current/` (أو `docs/assets/features/` حسب المحتوى)، وتسجيل كل صورة في `SOURCES.json` مع بصماتها وأبعادها ورخصتها.
4. **تحديث صفحة الأمان** `docs/upgrades-maintenance/security-updates.md` بأرقام البناء و ثغرات CVE من صفحة Apple الرسمية فقط.
5. **تحديث `CHANGELOG.md`** بإصدار جديد وفق Keep a Changelog.
6. **تحديث أرقام البناء** في `docs/current-version/system-overview.md` وأي موضع آخر يذكرها داخل التوثيق.

## 7. التشغيل المحلي وفتح طلب سحب (PR)

### المتطلبات
- Python 3.10 أو أحدث (المستودع يستخدم 3.12 في CI).
- ImageMagick (`identify`) لفحص الأبعاد — يُثبَّت في CI عبر `apt-get install -y imagemagick`.

### الفحوصات قبل الرفع
```bash
# 1) تحقق الوسائط: البصمات، الأبعاد، وروابط الصور داخل التوثيق
python3 tools/verify_media.py

# 2) اختبارات الوحدة
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

كلاهما يجب أن ينجح قبل فتح PR؛ الـ CI يشغّل نفس الأمرين تلقائياً على كل push إلى `main` وعلى كل PR عبر `.github/workflows/verify-media.yml`.

### فتح PR
1. أنشئ فرعاً descriptively: `git checkout -b docs/<الموضوع>`.
2. نفّذ الفحوصات أعلاه محلياً وتأكد من نجاحها.
3. ارفع التغييرات: `git add` + `git commit` (رسالة واضحة تشرح *ماذا* و*لماذا*) ثم `git push`.
4. افتح PR عبر GitHub، واذكر في الوصف:
   - ما الذي تغيّر ولماذا.
   - المصادر الرسمية لأي رقم جديد.
   - نتيجة تشغيل `python3 tools/verify_media.py` و`python3 -m unittest discover -s tools -p 'test_*.py' -v`.
   - ملاحظة عند إضافة صور: مصادرها ورخصها ومسار `SOURCES.json`.
5. راجع مراجعة الـ CI — لا يُدمج PR قبل نجاح خط "Verify Media".
