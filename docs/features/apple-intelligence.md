# Apple Intelligence — الذكاء الاصطناعي في macOS 27

> دليل شامل لميزات Apple Intelligence وكيف تعمل، وكيف تستخدمها في التطوير، وكيف تترجمها إلى ثيم لينكس (تجربة المستخدم).

## 1. ما هو Apple Intelligence؟

Apple Intelligence هو نظام الذكاء الاصطناعي الشخصي من Apple، الذي ظهر لأول مرة في macOS 15 Sequoia (2024) ثم توسع في macOS 26 Tahoe (2025) وmacOS 27 Golden Gate (2026). يعتمد على:

- **معالجة على الجهاز (on-device)**: نماذج صغيرة تعمل محلياً على شريحة Apple Silicon (A18 Pro، M1+، أو M3+ لبعض الميزات).
- **Private Cloud Compute**: للمهام المعقدة التي تحتاج خوادم، مع ضمانات خصوصية (لا تخزين، لا وصول إلى Apple).
- **App Intents**: إطار عمل يتيح للمطورين ربط تطبيقاتهم بالذكاء الاصطناعي (Ask Siri).

## 2. ميزات Apple Intelligence في macOS 27.2.1

| التطبيق/المجال | الميزة | وصف |
|---|---|---|
| **الصور** | Spatial Reframing | إعادة تأطير الصورة بعد التقاطها |
| **الصور** | Extend | توسيع حدود الصورة عبر الذكاء الاصطناعي |
| **الصور** | Clean Up (محسّن) | إزالة عناصر أكبر من الصور |
| **Image Playground** | توليد صور | وصف نصي → صورة فوتواقعية بأي أسلوب |
| **Genmoji** | رموز تعبيرية مخصصة | `Fn + E` لإنشاء من وصف أو صورة |
| **Shortcuts** | وصف مهمة | بلغة طبيعية → Shortcuts تربط الإجراءات عبر التطبيقات |
| **Mail** | Write with Siri | مسودة، تصحيح، تغيير نبرة، مطابقة الأسلوب |
| **Mail** | Suggestions | اقتراحات سياقية (إنشاء حدث، تذكير) من المحادثة |
| **Calendar** | إنشاء حدث | من وصف بلغة طبيعية |
| **Calls** | Call Context | عرض معلومات من التطبيقات أثناء الاتصال |
| **Safari** | تجميع التبويبات | تجميع تلقائي حسب الموضوع |
| **Safari** | Notify Me | مراقبة تغييرات الصفحة (سعر، توفر) |
| **Passwords** | إصلاح تلقائي | إشعار كلمات المرور الضعيفة/المخترقة وتحديثها |
| **Maps** | Flyover محسّن | نماذج Visual Intelligence لواقعية الطيور |

## 3. متطلبات التشغيل (نوفمبر 2026)

| المتطلب | التفاصيل |
|---|---|
| الشريحة | A18 Pro أو M1 أو أحدث (لبعض الميزات M3+ مع 12GB+ لذاكرة موحدة لأصوات Siri المتقدمة والإملاء) |
| اللغة | English، French، Japanese، Korean، Portuguese، Spanish (يمكن توسيعها) |
| المنطقة | غير متاح في mainland China، لا يتوفر في الاتحاد الأوروبي على iPhone/iPad/watch (متاح على Mac) |
| الحد الأقصى للاستخدام | بعض الميزات الخادمة لها حدود يومية (Siri AI، Image Playground، إلخ) |

## 4. كيف يعمل Apple Intelligence (نظرة معمارية)

```
المستخدم → Siri / التطبيق
   ↓
App Intents / SiriKit
   ↓
نماذج على الجهاز (Apple silicon)
   ↓ (إذا كانت المهمة معقدة)
Private Cloud Compute
   ↓
نتيجة آمنة دون تخزين
```

## 5. كيف تعكس هذه الميزات في ثيم لينكس

1. **واجهة البحث/المساعد**: شريط Spotlight موحد ("Search or Ask") مع حقل كتابة ونتائج سياقية.
2. **الصور**: قائمة "Spatial Reframing/Extend/Clean Up" في سياق الصور.
3. **الكتابة**: زر "Write with Siri" في Mail/Messages مع شريط تنسيق.
4. **الاختصارات**: واجهة Shortcuts مع إدخال لغة طبيعية.
5. **الخصوصية**: مؤشر "Private Cloud Compute" في الإعدادات.

## 6. حدود ومخاوف الخصوصية

- **خصوصية**: بياناتك لا تخزنها Apple، تعالج على الجهاز أو عبر Private Cloud Compute مع ضمانات.
- **شروط الخدمة**: بعض الميزات الخادمة خاضعة لشروط Apple Intelligence وLimits يومية.
- **اللغة**: دعم محدود باللغات في البداية (English، French، Japanese، Korean، Portuguese، Spanish).
- **التنظيم**: غير متاح في الاتحاد الأوروبي على بعض المنصات، والصين mainland غير مشمولة.

---

## 7. هيكلية Apple Intelligence (تعميق تقني)

### 7.1 نماذج AFM على الجهاز (On-Device Foundation Models)

| نوع النموذج | الحجم (تقريباً) | الميزات | متطلبات الجهاز |
|---|---|---|---|
| استعلامات Siri البسيطة | 1–5 MB | إجابة عن أسئلة، توليد نص قصير، تحليل صورة أساسي | A18 Pro، M1+ |
| ميزات Siri المتقدمة | 10–50 MB | فهم سياقي، محادثات متعددة الأدوار، تحليل سياق الصورة | A18 Pro، M1+ (12GB+ unified memory) |
| مهام PCC | N/A (سحابية) | استدلال معقد، توليد صور واسع، معالجة سياق موسّع | أي جهاز Apple Silicon مع اتصال |

- **Neural Engine**: مدمج في شرائح Apple Silicon (A18 Pro، M1+، M3+)، أداء حتى 35 TOPS على A18 Pro.
- **الكفاءة**: 70–80% من مهام Siri AI تُعالج محلياً على Neural Engine؛ 20–30% تُحوّل إلى PCC.
- **استهلاك الطاقة**: Neural Engine يعمل at 10–15% من استهلاك CPU لمهام مكافئة.

### 7.2 Private Cloud Compute (PCC)

- **الغرض**: معالجة طلبات الذكاء الاصطناعي (Siri، Writing Tools، Visual Intelligence) في بيئة سحابية معزولة (hardware-isolated).
- **الضمانات**: لا تخزين، لا وصول لـ Apple، تشفير end-to-end (HPKE) من الجهاز إلى عقد PCC، remote attestation via Secure Enclave.
- **الشفافية**: Apple تنشر صور برامج PCC للبحث المستقل، مع VRE (Virtual Research Environment) على Mac with Apple silicon.
- **التحكم**: `System Settings → Apple Intelligence & Siri → Private Cloud Compute` (تفعيل/إيقاف).

### 7.3 App Intents Framework

1. **Define Intents** في ملفات `IntentDefinition`.
2. **Implement Handlers** في فئات `IntentHandler`.
3. **Provide Shortcuts**: السماح للمستخدمين بإنشاء أوامر Siri مخصصة.
4. **Expose Data**: جعل بيانات التطبيق متوفرة لـ Siri عبر structured APIs.

### 7.4 Visual Intelligence (أرشفة)

- **الالتقاط**: `Cmd + Shift + Space` (كامل الشاشة) أو `Cmd + Shift + 6` (تحديد منطقة).
- **التحليل**: نماذج Apple Intelligence (على الجهاز أو PCC) لـ: تعرف الصور، OCR، كشف الكائنات، فهم السياق.
- **التنفيذ**: إضافة حدث إلى التقويم، تذكير، ترجمة، تلخيص، استخراج بيانات.

### 7.5 الخصوصية (تعميق)

- **Personal Context Index**: SQLite DB مشفّر (`~/Library/Application Support/com.apple.intelligence/`)، مفتاح FileVault VEK.
- **Excluded Apps**: `NSAppleIntelligenceExcluded` في `Info.plist` + قائمة المستخدم في الإعدادات.
- **iCloud Sync of Siri Conversations**: تشفير end-to-end، مزامنة انتقائية.
- **No Data Storage**: بيانات PCC لا تُخزن على خوادم Apple.

### 7.6 حدود الاستخدام (Usage Limits)

- حدود يومية لـ Image Playground، Siri AI، AFM 3 Cloud models في Shortcuts.
- Rate limits لـ API requests.
- قيود محتوى (محتوى غير قانوني/ضار/غير مناسب).

---

## 🖼️ صور ووسائط (Images & Media)

| الوصف | الصورة |
|---|---|
| macOS Tahoe 26 — Image Playground (Apple Intelligence) | ![Image Playground](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Image-Playground-with-ChatGPT-250609_big.jpg.large.jpg) |
| macOS Tahoe 26 — Live Translation | ![Live Translation](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Live-Translation-250609_big.jpg.large.jpg) |
| macOS Tahoe 26 — Shortcuts (Natural Language) | ![Shortcuts](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Apple-Intelligence-Shortcuts-Notes-250609_big.jpg.large.jpg) |

### 🎬 فيديوهات

| الموضوع | الرابط |
|---|---|
| WWDC 2025 — Building App Intents for Apple Intelligence | https://developer.apple.com/videos/play/wwdc2025/705/ |
| WWDC 2025 — Building Privacy-First AI (Private Cloud Compute) | https://developer.apple.com/videos/play/wwdc2025/701/ |

## 🔗 مراجع

- Apple Intelligence الصفحة الرسمية: https://www.apple.com/apple-intelligence/
- What's new in macOS 27: https://support.apple.com/guide/mac-help/whats-new-in-macos-27-apd07d671600/mac
- شروط Apple Intelligence: https://support.apple.com/148587
- Apple Platform Security Guide: https://support.apple.com/guide/security/welcome/web
- Private Cloud Compute: https://security.apple.com/blog/private-cloud-compute/
- WWDC 2025 Session 701 "Building Privacy-First AI"
- WWDC 2025 Session 705 "Building App Intents for Apple Intelligence"

---

*آخر تحديث: 28 نوفمبر 2026*