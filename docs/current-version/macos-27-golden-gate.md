# macOS 27 Golden Gate — التفاصيل التقنية الكاملة (الإصدار 27.2.1)

> معلومات مفصلة عن أحدث إصدار من macOS، كيف يعمل، شكله، الاختلافات الجوهرية عن macOS 26 Tahoe، الأجهزة المدعومة، وكيفية استخدامه كمرجع لبناء ثيم لينكس.

---

## 1. نظرة عامة

| البند | القيمة |
|---|---|
| الاسم | macOS 27 Golden Gate |
| أحدث إصدار فرعي | **27.2.1** |
| تاريخ الإطلاق الرئيسي | 14 سبتمبر 2026 |
| تاريخ التحديث الأحدث | 9 نوفمبر 2026 |
| الاسم الرمزي الداخلي (Codename) | Honeycrisp & Fizz |
| إصدار Darwin | 26.x (يعادل macOS 26 Tahoe/25) |
| البناء (Build) | 26B131 |
| المعمارية المدعومة | **Apple Silicon فقط** (أيقاف دعم Intel بالكامل) |
| واجهة المستخدم | Liquid Glass محسّن مع شريط تخصيص الشفافية (Ultra-clear → Tinted) |
| اللغات المدعومة لـ Siri AI | English، French، Japanese، Korean، Portuguese، Spanish (بلا mainland China، لا يتوفر في الاتحاد الأوروبي في وقت الإطلاق) |

---

## 2. ما الذي تغير عن macOS 26 Tahoe؟

| العنصر | macOS 26 Tahoe | macOS 27 Golden Gate |
|---|---|---|
| التصميم | Liquid Glass أول ظهور، شريط قوائم شفاف | Liquid Glass محسّن، انكسار الضوء أكثر توحداً، تباين أفضل، شريط تخصيص الشفافية |
| المساعد | Siri التقليدي | Siri AI (محادثات، إجراءات في التطبيقات، تطبيق Siri مخصص) |
| الذكاء البصري | غير موجود على Mac | Visual Intelligence (اختيار منطقة من الشاشة، Cmd-Shift-Space / Cmd-Shift-6 / Cmd-Shift-5) |
| سفاري | علامات التبويب العادية | تجميع علامات التبويب تلقائياً حسب الموضوع، Safari Notify Me لمراقبة الصفحات |
| كلمات المرور | تطبيق Passwords أساسي | إشعارات كلمات المرور الضعيفة/المخترقة، تحديث تلقائي لكلمات المرور |
| البريد | بحث تقليدي | ترتيب نتائج البريد حسب الصلة (Relevance ranking) |
| الخرائط | Flyover عادي | Flyover محسّن بنماذج Visual Intelligence |
| الأداء | أساسي | AirDrop أسرع، تصفح ملفات الشبكة أسرع، تحميل صفحات سفاري البداية أسرع |
| الدعم | Intel + Apple Silicon | Apple Silicon فقط |

---

## 3. الميزات الرئيسية بالتفصيل

### أ. Siri AI (المساعد الجديد)

Siri AI هو المساعد الجديد المدعوم بـ Apple Intelligence، ويظهر في مكانين:

1. **Spotlight المدمج**: شريط بحث موحد ("Search or Ask") يظهر بضغط `Cmd + Space`؛ يمكن البحث في الملفات والتطبيقات أو سؤال Siri AI مباشرة ("Ask Siri" كأفضل نتيجة).
2. **تطبيق Siri مخصص**: يجمع جميع المحادثات في مكان واحد، يدعم التثبيت (pinning)، ومزامنة المحادثات عبر الأجهزة عبر iCloud.

**ما يمكن لـ Siri AI فعله على Mac:**
- محادثات طبيعية ذهاباً وإياباً (ask, brainstorm, research).
- البحث في الصور والرسائل والملاحظات بناءً على السياق الشخصي (personal context).
- إجراء إجراءات في التطبيقات: Messages، Music، Reminders، Mail (تعديل رسالة مرسلة، إضافة أغنية لقائمة تشغيل، إضافة تذكير).
- الكتابة بمساعدة Siri في أي حقل كتابة: مسودة جديدة، تصحيح، إعادة صياغة، تغيير النبرة، وتطابق أسلوب الكتابة.
- تخصيص صوت Siri (سرعة التحدث، التعبير العاطفي).
- الوصول إلى معرفة عامة عبر الإنترنت.
- Private Cloud Compute لمعالجة البيانات الحساسة بشكل آمن دون تخزينها لدى Apple.

### ب. Visual Intelligence (الذكاء البصري)

يجلب ميزة Visual Intelligence من iPhone إلى Mac للمرة الأولى.

**كيفية الوصول:**
- `Cmd + Shift + Space` — تحديد نافذة وطرح سؤال على Siri حول محتواها.
- `Cmd + Shift + 6` — التقاط منطقة من الشاشة.
- `Cmd + Shift + 5` — ثم اختيار رمز Visual Intelligence لتحديد منطقة متغيرة من الشاشة.

**ماذا يمكن فعله:**
- طرح أسئلة حول أي محتوى على الشاشة (صور، PDF، نصوص، مواقع ويب).
- إضافة أحداث إلى تقويم من صورة لجدول زمني.
- ترجمة، تلخيص، تحديد كائنات.
- الحصول على معلومات غذائية للأطعمة أو تقسيم الفاتورة (splitting a bill).
- إرسال معلومات الشاشة إلى تطبيقات مثل Calendar أو Reminders.

### ج. Apple Intelligence

توسيعApple Intelligence ليشمل التطبيقات الأكثر استخداماً:

| التطبيق | الميزة |
|---|---|
| **الصور (Photos)** | Spatial Reframing (إعادة تشكيل الصورة بعد التقاطها)، أداة Extend (توسيع حدود الصورة)، أداة Clean Up محسّنة لإزالة الأشياء المشتتة |
| **Image Playground** | إنشاء صور فريدة عالية الجودة بأي أسلوب بما في ذلك الفوتواقعية |
| **Genmoji** | إنشاء رموز تعبيرية مخصصة من وصف نصي أو صورة (`Fn + E`) |
| **Shortcuts** | وصف مهمة بلغة طبيعية ويحولها Shortcuts إلى إجراءات عبر تطبيقات متعددة |
| **البريد (Mail)** | كتابة بمساعدة Siri من شريط التنسيق الجديد، اقتراحات لإنشاء أحداث تقويم أو تذكيرات من سياق المحادثة |
| **التقويم (Calendar)** | إنشاء حدث من وصف بلغة طبيعية |
| **المكالمات (Calls)** | Call Context — عرض معلومات من التطبيقات أثناء الاتصال (مثل رقم تأكيد من البريد عند الاتصال بشركة طيران) |
| **سافاري (Safari)** | تجميع علامات التبويب حسب الموضوع، مراقبة الصفحات (Notify Me) |

### د. Liquid Glass — تصميم الواجهة (المزيد في ui-design/liquid-glass.md)

macOS 27 Golden Gate يحسن Liquid Glass الذي ظهر في macOS 26 Tahoe:

- **شريط تخصيص الشفافية (Slider)**: من "Ultra-clear" (شفاف جداً) إلى "Tinted" (ملون بالكامل)، الافتراضي في المنتصف.
- **الشريط الأدوات الموحد (Uniform toolbars)**: عناوين النص ومجموعات الأوضاع أكثر وضوحاً.
- **الجوانب الجانبية من الحافة إلى الحافة (Edge-to-edge sidebars)**: sidebars لا تطفو بعد الآن وتستخدم ألوان الرموز مرة أخرى.
- **نوافذ متساوية Półنقط الزوايا**: زوايا النوافذ أقل حدة من الإصدارات السابقة، اتساق في نصف قطر الزوايا.
- **الظلال**: ظلال النوافذ محدثة لتمييز النافذة النشطة بسهولة.
- **القائمة العلوية (Menu Bar)**: شفافة بالكامل، مع إمكانية إعادة تعبئتها عبر إعدادات إمكانية الوصول (Reduce transparency).

---

## 4. التوافق — الأجهزة المدعومة

macOS 27 Golden Gate يعمل فقط على Mac بمعالجات Apple Silicon:

| الجهاز | السنوات المدعومة |
|---|---|
| MacBook Neo | 2026 |
| MacBook Air مع Apple Silicon | 2020 وأحدث |
| MacBook Pro مع Apple Silicon | 2020 وأحدث |
| MacBook Pro مع شاشة PROLED XDR | 2026 |
| iMac مع Apple Silicon | 2021 وأحدث |
| Mac mini مع Apple Silicon | 2020 وأحدث |
| Mac Studio | 2022 وأحدث |
| Mac Pro مع Apple Silicon | 2023 |

> **ملاحظة هامة للمصممين الذين يريدون بناء ثيم لينكس:** macOS 27 eliminado دعم Intel نهائياً، وبالتالي فإن أي ثيم يستهدف macOS 27 يجب أن يراعي أحدث واجهة فقط (Liquid Glass مع شريط تخصيص الشفافية، Siri AI، Visual Intelligence).

---

## 5. تحديثات الأمان (نوفمبر 2026)

| الإصدار | تاريخ الإصدار | رقم البناء | المحتوى |
|---|---|---|---|
| macOS 27.2.1 Golden Gate | 9 نوفمبر 2026 | 26B131 | تصحيحات أمان لـ Messages، Bluetooth، AirPlay، ومكونات نظام أخرى |
| macOS 26.7.3 Tahoe | 9 نوفمبر 2026 | 25G342 | تحديث أمان لنظام Tahoe |
| macOS 15.8.3 Sequoia | 9 نوفمبر 2026 | 24H241 | تحديث أمان لنظام Sequoia |

Apple تصدر تحديثات الأمان للإصدار الرئيسي الحالي والنظامين السابقين رئيسيين على الأقل.

---

## 6. كيف يعمل النظام (نظرة معمارية مختصرة)

| المكون | الوصف |
|---|---|
| **النواة (Kernel)** | XNU (Darwin) — نواة هجينة تجمع بين Mach وBSD |
| **نظام الملفات** | APFS (Apple File System) — مع دعم Snapshots، التشفير، والمساحات المشتركة |
| **إدارة النوافذ** | Window Server مع Liquid Glass layer浮 فوق المحتوى (Separation بين طبقة التحكم وطبقة المحتوى) |
| **إطار الواجهة** | AppKit مع `NSGlassEffectView` لتأثير Liquid Glass على أشرطة الأدوات، الجوانب الجانبية، والأزرار |
| **الذكاء الاصطناعي** | Apple Intelligence على الجهاز (on-device) مع Private Cloud Compute للمهام الخادمة |
| **إدارة الطاقة** | Unified memory architecture على شرائح Apple Silicon |

---

## 7. 어떻게 يمكن استخدام هذا التوثيق لبناء ثيم لينكس

للحصول على ثيم لينكس يطابق macOS 27 Golden Gate بأحدث نسخة بنفس السلاسة والجمال:

1. **الواجهة**: قلّد Liquid Glass (شفافية، انكسار الضوء، تأثيرات حافة ناعمة، شريط تخصيص الشفافية منUltra-clear إلى Tinted).
2. **الأيقونات**: SF Symbols + أيقونات multi-layered مع apariences light/dark/clear.
3. **الخط**: SF Pro (خط النظام)، مع مقياس وزن وعرض وارتفاع الأرقام الديناميكي.
4. **الحركة**: نافذة تهبط من الأعلى (Mission Control)، تأثيرات Лени من Liquid Glass، تحولات ناعمة بين light/dark.
5. **الشريط العلوي**: شريط قوائم شفاف بالكامل مع إمكانية إظهاره.
6. **الأزرار والتنقل**: شريط أدوات موحد، جوانب جانبية من الحافة إلى الحافة، ألوان الرموز في الجوانب الجانبية.

---

## 🖼️ صور ووسائط (Images & Media)

> جميع الصور © Apple Inc.، تُستخدم لأغراض التوثيق التعليمي. للحصول على أحدث لقطات شاشة، راجع [apple.com/os/macos](https://www.apple.com/os/macos/) و[WWDC 2026](https://developer.apple.com/wwdc26/).

### macOS 27 Golden Gate — لقطات رسمية

| الوصف | الصورة |
|---|---|
| About This Mac (macOS 27 Golden Gate) | ![About This Mac — macOS 27 Golden Gate](https://cdsassets.apple.com/live/7WUAS350/images/macos/golden-gate/macos-27-golden-gate-apple-menu-about-this-mac.png) |

### macOS 26 Tahoe — لقطات رسمية (Apple Newsroom)

| الوصف | الصورة |
|---|---|
| Hero (macOS Tahoe 26) | ![macOS Tahoe 26 Hero](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-hero-250609_big.jpg.large.jpg) |
| Lock Screen (Liquid Glass) | ![Lock Screen](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Lock-Screen-250609_big.jpg.large.jpg) |
| Control Center | ![Control Center](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Control-Center-250609_big.jpg.large.jpg) |
| Messages | ![Messages](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Messages-250609_big.jpg.large.jpg) |
| Safari | ![Safari](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Safari-250609_big.jpg.large.jpg) |
| Image Playground (Apple Intelligence) | ![Image Playground](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Image-Playground-with-ChatGPT-250609_big.jpg.large.jpg) |
| Live Translation | ![Live Translation](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Live-Translation-250609_big.jpg.large.jpg) |
| Shortcuts (Natural Language) | ![Shortcuts](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Shortcuts-Notes-250609_big.jpg.large.jpg) |

### 🎬 فيديوهات رسمية (WWDC)

| الموضوع | الرابط |
|---|---|
| WWDC 2026 — macOS Golden Gate | https://developer.apple.com/wwdc26/ |
| WWDC 2025 — Meet Liquid Glass | https://developer.apple.com/videos/play/wwdc2025/219/ |
| WWDC 2025 — Build an AppKit app with the new design | https://developer.apple.com/videos/play/wwdc2025/310/ |
| Apple — macOS 27 Golden Gate page | https://www.apple.com/os/macos/ |
| Apple — What's new in macOS 27 | https://support.apple.com/guide/mac-help/whats-new-in-macos-27-apd07d671600/mac |

---

## 🔗 مراجع سريعة

| المصدر | الرابط |
|---|---|
| macOS 27 على Apple | https://www.apple.com/os/macos/ |
| ملاحظات تحديث macOS 27 | https://support.apple.com/en-us/127257 |
| توافق الأجهزة | https://support.apple.com/en-us/127257#compatibility |
| Liquid Glass (مطورين) | https://developer.apple.com/videos/play/wwdc2025/219/ |
| Ars Technica — Review macOS 27 | https://arstechnica.com/gadgets/2026/09/macos-27-golden-gate-the-ars-technica-review/ |

---

*آخر تحديث: 28 نوفمبر 2026*
