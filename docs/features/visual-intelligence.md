# Visual Intelligence — الذكاء البصري على Mac

> كيف تعمل ميزة Visual Intelligence في macOS 27 Golden Gate، كيف تصل إليها، وماذا تفعل.

## 1. ما هي Visual Intelligence؟

ميزة ظهرت أولاً على iPhone ثم وصلت إلى Mac لأول مرة في macOS 27 Golden Gate. تتيح لك:

- تحديد أي منطقة من الشاشة (صورة، PDF، نص، موقع ويب).
- طرح أسئلة على Siri AI حول ما تراه.
- اتخاذ إجراءات (إضافة حدث، تذكير، ترجمة، تلخيص، معلومات غذائية، تقسيم فاتورة).

## 2. طرق الوصول

| الاختصار | الوظيفة |
|---|---|
| `Cmd + Shift + Space` | تحديد نافذة كاملة وطرح سؤال على Siri |
| `Cmd + Shift + 6` | التقاط منطقة من الشاشة |
| `Cmd + Shift + 5` | فتح أداة اللقطة ثم اختيار رمز Visual Intelligence لتحديد منطقة متغيرة |

## 3. أمثلة

| السيناريو | ماذا تفعل |
|---|---|
| صورة لجدول زمني | "أضف هذا الحدث إلى التقويم" |
| صفحة منتج على موقع تجاري | "ما سعر هذا المنتج؟" أو "هل يتوفر؟" |
| مستند PDF | "لخص هذه الصفحة" أو "ترجمها" |
| صورة طعام | "كم السعرات الحرارية؟" (معلومات غذائية) |
| فاتورة مطعم | "قسّم الفاتورة بين 3 أشخاص" |
| نافذة كود | "اشرح ماذا يفعل هذا الجزء" |

## 4. كيف تعمل (نظرة تقنية)

- **الالتقاط**: نظام اللقطة (Screenshot) مع اختيار منطقة.
- **التحليل**: نماذج Apple Intelligence (محلياً + Private Cloud Compute) تحلل المحتوى.
- **الربط**: App Intents enables Siri بالتفاعل مع التطبيقات (Calendar، Reminders، Mail).

## 5. الخصوصية

- الصورة/المحتوى المحدد يعالج آمناً؛ البيانات الحساسة عبر Private Cloud Compute دون تخزين.

## 6. كيف تعكس Visual Intelligence في ثيم لينكس

1. **اختصار لوحة المفاتيح**: `Meta + Shift + Space` (Linux) لفتح أداة التحديد.
2. **نافذة تحليل**: قائمة إجراءات بعد التحديد (Translate، Summarize، Ask، Add to Calendar).
3. **تكامل مع التطبيقات**: إرسال المحتوى إلى التقويم/المذكرات.

---

## 🖼️ صور ووسائط (Images & Media)

| الوصف | الصورة |
|---|---|
| macOS Tahoe 26 — Safari (Visual Intelligence context) | ![Safari](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Safari-250609_big.jpg.large.jpg) |
| macOS Golden Gate — About This Mac | ![About This Mac](https://cdsassets.apple.com/live/7WUAS350/images/macos/golden-gate/macos-27-golden-gate-apple-menu-about-this-mac.png) |

### 🎬 فيديوهات

| الموضوع | الرابط |
|---|---|
| WWDC 2026 — macOS Golden Gate (Visual Intelligence) | https://developer.apple.com/wwdc26/ |

## 🔗 مراجع

- Apple — Visual Intelligence: https://www.apple.com/os/macos/
- MacRumors — macOS Golden Gate features: https://www.macrumors.com/guide/macos-golden-gate-10-features-2/
- 9to5Mac — macOS 27: https://9to5mac.com/2026/09/14/macos-27-golden-gate-now-available-here-is-everything-new/

---

*آخر تحديث: 28 نوفمبر 2026*