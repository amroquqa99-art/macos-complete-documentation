# التوافق والترقية (Compatibility & Upgrade Paths)

> قائمة الأجهزة المدعومة، مسارات الترقية، ومتطلبات macOS 27.2.1 Golden Gate.

## 1. الأجهزة المدعومة رسمياً (Apple Silicon فقط)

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

## 2. الأجهزة **غير** المدعومة (Intel Macs)

جميع أجهزة Mac بمعالجات Intel لم تعد مدعومة منذ macOS 27 Golden Gate:

- MacBook Pro 16-inch (2019)
- MacBook Pro 13-inch 4-port (2020)
- iMac 27-inch (2020)
- iMac Pro (2017)
- Mac Pro (2019)

> هذه الأجهزة يمكن أن تستمر في تشغيل macOS 26 Tahoe أو macOS 15 Sequoia مع تحديثات الأمان فقط.

## 3. مسارات الترقية (Upgrade Paths)

| النظام الحالي | مسار الترقية |
|---|---|
| macOS 27 (27.0 أو 27.1) | تحديث مباشر إلى 27.2.1 عبر **System Settings → General → Software Update** |
| macOS 26 Tahoe | تحديث مباشر إلى macOS 27 عبر Software Update |
| macOS 15 Sequoia | تحديث مباشر إلى macOS 27 عبر Software Update |
| macOS 14 Sonoma أو أقدم | يجب الترقية أولاً إلى macOS 15 Sequoia أو macOS 26 Tahoe، ثم إلى macOS 27 |

## 4. متطلبات التخزين

- المساحة الحرة المطلوبة: **~25 GB** على الأقل لترقية macOS 27.

## 5. التحقق من التوافق قبل الترقية

```bash
# في Terminal:
sw_vers
# أو عبر Apple Menu → About This Mac → More Info
```

## 6. بناء ثيم لينكس — ماذا يعني التوافق؟

- macOS 27 **لا يدعم Intel**، وبالتالي ثيم لينكس مستوحى من macOS 27 يجب أن يركز على **أحدث واجهة (Liquid Glass، Siri AI، Visual Intelligence)** فقط.
- لا حاجة لتقليد سلوكيات macOS الأقدم (مثل الشريط العلوي غير الشفاف، أو dock التقليدي).

---

## 🔗 مراجع

- توافق macOS 27: https://support.apple.com/en-us/127257#compatibility
- ترقية macOS: https://support.apple.com/guide/macos-help/upgrade-macos-mh35478/mac

---

*آخر تحديث: 28 نوفمبر 2026*