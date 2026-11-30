# قنوات التحديث (Update Channels)

> كيفية تلقي تحديثات macOS، أنواع الإصدارات، وكيفية الاشتراك في القنوات التجريبية.

## 1. القناة المستقرة (Stable / Public Release)

- **مصدر**: **System Settings → General → Software Update**.
- **التكرار**: تحديثات رئيسية سنوياً (سبتمبر/أكتوبر)، تحديثات فرعية شهرياً/شبه شهرية، تحديثات الأمان عند الحاجة.
- **الآلية**: Apple تدفع الإصدارات عبر نظام التحديث المدمج في النظام.

## 2. برنامج المطورين (Apple Developer Program)

- **التكلفة**: $99/سنة (Apple Developer Program).
- **الإصدارات**: Developer Beta 1–5 (أو أكثر) بعد WWDC (يونيو).
- **الموقع**: developer.apple.com/download
- **ملاحظة**: يتطلب تسجيل جهاز Mac في حساب المطور.

## 3. برنامج بيتا العامة (Public Beta)

- **التكلفة**: مجاني (يتطلب Apple ID).
- **الإصدار**: يأتي بعد Developer Beta بأسبوعين تقريباً.
- **التسجيل**: beta.apple.com

## 4. Rapid Security Response (RSR)

- **ما هو**: تحديثات أمنية صغيرة وسريعة تُثبت تلقائياً دون إعادة تشغيل كاملة (في معظم الحالات).
- **التفعيل**: System Settings → General → Software Update → "Install Security Responses and system files".
- **مثال**: تحديثات Nov 9, 2026 (27.2.1، 26.7.3، 15.8.3) كانت تتضمن RSR.

## 5. التحقق من إصدار البناء (Build Number)

| النظام | الإصدار | البناء (Build) |
|---|---|---|
| macOS 27.2.1 Golden Gate | 27.2.1 | 26B131 |
| macOS 26.7.3 Tahoe | 26.7.3 | 25G342 |
| macOS 15.8.3 Sequoia | 15.8.3 | 24H241 |

```bash
# عرض رقم البناء في Terminal:
sw_vers -buildVersion
```

## 6. كيفية تحديث التوثيق عند إصدار جديد

عند صدور تحديث جديد (principal أو فرعي):

1. تحديث رقم الإصدار والبناء في `current-version/macos-27-golden-gate.md`.
2. إضافة صف في `history/macos-version-timeline.md`.
3. تحديث `upgrades-maintenance/security-updates.md` بـ CVE (إن وجدت).
4. تشغيل GitHub Action `generate-changelog` (انظر `github-publish/ci-cd-workflows.md`).

---

## 🔗 مراجع

- Software Update: https://support.apple.com/guide/mac-help/keep-your-mac-up-to-date-mchlpx1065/mac
- Apple Beta Program: https://beta.apple.com
- Background Security Improvements: https://support.apple.com/en-us/102657

---

*آخر تحديث: 28 نوفمبر 2026*
