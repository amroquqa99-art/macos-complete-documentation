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

## 🔗 مراجع

- Apple Intelligence الصفحة الرسمية: https://www.apple.com/apple-intelligence/
- What's new in macOS 27: https://support.apple.com/guide/mac-help/whats-new-in-macos-27-apd07d671600/mac
- شروط Apple Intelligence: https://support.apple.com/148587

---

*آخر تحديث: 28 نوفمبر 2026*