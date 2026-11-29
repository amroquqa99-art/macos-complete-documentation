# تحديثات الأمان (Security Updates)

> سجل تحديثات الأمان لـ macOS 27.2.1، 26.7.3، 15.8.3 (نوفمبر 2026).

## 1. تحديث 9 نوفمبر 2026

| النظام | الإصدار | البناء | المكونات المصلحة |
|---|---|---|---|
| macOS Golden Gate | 27.2.1 | 26B131 | Messages، Bluetooth، AirPlay، ومكونات نظام أخرى |
| macOS Tahoe | 26.7.3 | 25G342 | نفس المكونات أعلاه |
| macOS Sequoia | 15.8.3 | 24H241 | نفس المكونات أعلاه |

## 2. نوعية الإصلاحات

- **Memory Safety**: معالجات الذاكرة الآمنة.
- **Input Validation**: التحقق من المدخلات في Messages وAirPlay.
- **Bluetooth**: إصلاح ثغرات تنفيذ كود عن بعد عبر Bluetooth.
- **Kernel**: تصحيحات على مستوى النواة (XNU).

## 3. كيفية معرفة CVE

- Apple تنشر CVE على: https://support.apple.com/en-us/HT201222
- لكل تحديث أمان، Apple تدرج CVE IDs (مثال: CVE-2026-XXXXX).

## 4. نافذة الدعم الأمني

| النظام | الحالة |
|---|---|
| macOS 27 (الإصدار الحالي) | تحديثات ميزات + أمان |
| macOS 26 (الإصدار السابق) | تحديثات أمان فقط |
| macOS 15 (الإصدار قبل السابق) | تحديثات أمان فقط |

> Apple عادة ما تدعم الإصدار الحالي + الإصدارين السابقين رئيسيين، لكن هذا **غير مضمون** رسمياً لفترات طويلة.

## 5. تطبيقات التحديثات تلقائياً

```bash
# تفعيل التحديثات التلقائية (Security Responses):
sudo defaults write /Library/Preferences/com.apple.SoftwareUpdate AutomaticCheckEnabled -bool true
sudo defaults write /Library/Preferences/com.apple.SoftwareUpdate ConfigDataInstall -bool true
```

---

## 🔗 مراجع

- Apple Security Updates: https://support.apple.com/en-us/HT201222
- macOS 27.2.1 Release Notes: https://support.apple.com/en-us/127257

---

*آخر تحديث: 28 نوفمبر 2026*