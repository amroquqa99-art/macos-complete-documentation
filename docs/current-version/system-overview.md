# نظرة عامة على نظام macOS 27 Golden Gate — كل التفاصيل

> وثيقة شاملة تصف النظام الحالي (macOS 27.2.1 Golden Gate، 9 نوفمبر 2026) بكل تفصيل — المعمارية، التقنيات، الواجهة، الميزات، الأمان، والأداء. مرجع لمن يريد بناء ثيم/توزيعة لينكس تحاكي macOS.

---

## 1. ما هو macOS؟

macOS هو نظام تشغيل سطح المكتب من Apple، مبني على **Darwin** (نواة XNU + بيئة BSD). الإصدار 27 Golden Gate (27.2.1) هو **الإصدار 23 من macOS** (بما في ذلك Mac OS X)، وال**أول إصدار يتخلى عن دعم Intel** (Apple Silicon فقط).

| البند | القيمة |
|---|---|
| الاسم | macOS 27 Golden Gate |
| أحدث إصدار | 27.2.1 (9 نوفمبر 2026) |
| البناء | 26B131 |
| Darwin | 26.x |
| Name internal | Honeycrisp & Fizz |
| المعمارية | Apple Silicon (ARM64) فقط |
| واجهة المستخدم | Liquid Glass (محسّن) + شريط تخصيص الشفافية |
| الميزة الأبرز | Siri AI (محادثات، إجراءات، تطبيق Siri، Write with Siri) |
| Visual Intelligence | `Cmd+Shift+Space` / `Cmd+Shift+6` / `Cmd+Shift+5` |
| Apple Intelligence | AFM على الجهاز + Private Cloud Compute |

---

## 2. المعمارية (Architecture)

### 2.1 طبقات النظام

```
┌─────────────────────────────────────────────┐
│  Applications (AppKit, SwiftUI, Catalyst)   │
├─────────────────────────────────────────────┤
│  Frameworks (Foundation, CoreServices, ...)  │
├─────────────────────────────────────────────┤
│  XPC / launchd / WindowServer / CoreAnimation│
├─────────────────────────────────────────────┤
│  XNU Kernel (Mach + BSD + IOKit)            │
├─────────────────────────────────────────────┤
│  Boot ROM → iBoot → SSV (Signed System Vol) │
├─────────────────────────────────────────────┤
│  Apple Silicon (CPU + GPU + Neural Engine)   │
└─────────────────────────────────────────────┘
```

### 2.2 النواة (XNU)

- **XNU** = "X is Not Unix" — نواة هجينة:
  - **Mach**: مهام، خيوط، ذاكرة افتراضية، IPC (منافذ Mach).
  - **BSD**: عمليات، POSIX، نظام الملفات، сеть.
  - **IOKit**: C++ API لبرامج التشغيل.
- **الملفات المفتوحة**: https://github.com/apple-oss-distributions/xnu
- **مجلدات رئيسية**: `osfmk/` (Mach)، `bsd/` (BSD)، `iokit/` (IOKit)، `security/` (MAC policy).

### 2.3 الذاكرة

- **Unified Memory Architecture (UMA)**: CPU وGPU يشتركان في حوض ذاكرة فعلي.
- **Per-process virtual address spaces** مع page tables.
- **Memory compression** + swap ( compressed pages).
- **Memory pressure levels**: normal/warn/critical.
- **أداة المراقبة**: `vm_stat` (صفحات free/active/inactive/wired/compressed).

### 2.4 التخزين

- **APFS** (Apple File System):
  - Container-based (وحدات تخزين مشتركة للمساحة الحرة).
  - Snapshots (لقطات عند نقطة زمنية).
  - Clones (نسخة ملف/دليل تتشارك الكتل في البداية، تفصل عند الكتابة).
  - Per-file/per-extent encryption.
  - **SSV** (Signed System Volume): `/System` mounted read-only، sealed APFS snapshot.
- **FileVault 2**: full-volume encryption (XTS-AES-128/256).
- **أداة**: `diskutil apfs list`.

### 2.5 الرسومات (Graphics)

- **Metal**: واجهة GPU من Apple (compute + rendering).
- **Core Animation**: طبقات للرسوم والحركة.
- **WindowServer**: يجمع surfaces النوافذ ليكوّن المشهد.
- **Compositor**: تكوين الإطار (frame composition) at display refresh rate.

### 2.6 الشبكة

- **Network.framework** + BSD sockets.
- **Bonjour** (mDNS) لاكتشاف الخدمات المحلية.
- **Network Extension**: VPN، فلاتر الشبكة (نقاط امتداد).
- **Core Bluetooth**: BLE للتطبيقات.
- **AirDrop/AirPlay**: ميزات نظام (بروتوكولاتها غير مفتوحة بالكامل).

### 2.7 الصوت والوسائط

- **Core Audio**: أجهزة الصوت، مسارات، الالتقاط/التشغيل.
- **AVFoundation**: وسائط (playback، recording، editing).
- **MediaToolbox**: معالجة وسائط.

### 2.8 تشغيل التطبيقات

- **Bundle (.app)**: `Contents/Info.plist`، `Contents/MacOS`، resources.
- **Launch Services**: يحدد التطبيق المناسب للملف/الرابط.
- **dyld**: يحمّل المكتبات (dynamic linker).
- **Universal Binary**: شرائح لمعمارية المعالج.
- **Rosetta 2**: يترجم تطبيقات Intel المدعومة (دعم التطبيق يختلف عن دعم إقلاع النظام).

### 2.9 فضاء المستخدم (User Space)

- **launchd**: يدير services (LaunchDaemons system-wide، LaunchAgents per-user).
- **XPC**: IPC بين عمليات منفصلة (مستوى API أعلى من منافذ Mach).
- **WindowServer**: window compositor.
- **CoreServices / LaunchServices**: services الأساسية.

---

## 3. واجهة المستخدم (UI)

### 3.1 Liquid Glass

- **المادة**: شفافة، reflect/refract، specular highlights، adaptive light/dark.
- **المتغيرات**: Regular (متكيف) / Clear (شفاف دائم، needs dimming).
- **شريط التخصيص**: Ultra-clear → Tinted (slider in Appearance settings).
- **التطبيق**: شريط القوائم (شفاف بالكامل)، أشرطة الأدوات (uniform)، الجوانب الجانبية (edge-to-edge)، نوافذ (rounded corners، shadows).
- **Accessibility**: Reduce Transparency، Increase Contrast، Reduce Motion.

### 3.2 Liquid Glass — تفاصيل تقنية

- **Lensing**: انحراف الضوء (refraction) — محاكاة زجاج في الطبيعة.
- **Adaptive Appearance**: تتحول تلقائياً light/dark بناءً على خلفية المحتوى.
- **Scroll Edge Effects**: تلاشي المحتوى تحت العنصر (soft-edge / hard-edge).
- **NSGlassEffectView**: API لتطبيق Glass على عناصر مخصصة (AppKit).
- **متغيرات**: Regular (الأكثر استخداماً)، Clear (فوق محتوى غني بصرياً).

### 3.3 الخطوط (Typography)

- **SF Pro**: خط النظام. تُصمم الأرقام ديناميكياً (وزن/عرض/ارتفاع).
- **SF Symbols**: أيقونات system (vector، multi-weight).
- **Dynamic Type**: تغيير حجم الخط (accessibility).

### 3.4 الأيقونات (Icons)

- **Multi-layered**: طبقات Liquid Glass.
- **Appearances**: light / dark / clear / colorful tints.
- **Folder customization**: colors + symbols/emoji.
- **Corner radius**: متساوٍ (uniform) في macOS 27.

### 3.5 الحركة (Motion)

- **Mission Control**: نافذة "Mission Control" تنزل من الأعلى (glass pane).
- **Window shadows**: محدثة، تميّز النافذة النشطة.
- **Transition animations**: ناعمة بين light/dark، ظهور/اختفاء Liquid Glass (lensing modulation).

---

## 4. Siri AI و Apple Intelligence

(راجع `docs/features/apple-intelligence.md` و `docs/features/siri-ai.md` و `docs/features/visual-intelligence.md`)

### 4.1 Siri AI — الميزات

- **محادثات**: ذهاباً وإياباً، عصف ذهني، بحث، تنفيذ مهام.
- **السياق الشخصي**: صور، رسائل، بريد، ملاحظات.
- **الإجراءات**: Messages، Music، Reminders، Mail.
- **الكتابة**: مسودة، تصحيح، إعادة صياغة، تغيير نبرة.
- **تطبيق Siri**: مخصص، pinning، iCloud sync.
- **Visual Intelligence**: `Cmd+Shift+Space` / `Cmd+Shift+6` / `Cmd+Shift+5`.
- **اللغات**: English، French، Japanese، Korean، Portuguese، Spanish.
- **الخصوصية**: Private Cloud Compute (HPKE، no storage، no Apple access).

### 4.2 Apple Intelligence — الميزات

- **Photos**: Spatial Reframing، Extend، Clean Up (محسّن).
- **Image Playground**: توليد صور (photorealistic + artistic).
- **Genmoji**: `Fn+E`.
- **Shortcuts**: وصف بلغة طبيعية → إجراءات.
- **Mail**: Write with Siri، Suggestions.
- **Calendar**: إنشاء حدث من وصف.
- **Calls**: Call Context.
- **Safari**: Tab grouping، Notify Me.

---

## 5. الأمان (Security)

(راجع `docs/current-version/platform-security.md`)

### 5.1 طبقات الأمان

- **Secure Enclave**: معالج أمان معزول (AES-256، TRNG، UID/GID).
- **Secure Boot**: Boot ROM → iBoot → SSV (RSA-4096/ECDSA-P384).
- **Code Signing + Notarization**: هوية + سلامة + فحص Apple.
- **Gatekeeper**: سياسة فتح البرامج (App Store / Identified Developers / Anywhere).
- **SIP**: قيود على `/System`، `/usr`، `/bin`، `/sbin`، `/var`.
- **App Sandbox + Hardened Runtime**: عزل per-app.
- **TCC**: موافقات على Camera، Microphone، Screen Recording، Full Disk Access، etc.
- **FileVault**: full-volume encryption (XTS-AES-128/256).
- **Keychain**: إدارة بيانات الاعتماد (iCloud Keychain sync).
- **Passkeys**: WebAuthn، private key في Secure Enclave.

### 5.2 Apple Intelligence Privacy

- **Private Cloud Compute**: HPKE encryption، no storage، no Apple access، remote attestation.
- **On-Device Processing**: 70-80% of Siri tasks locally.
- **Excluded Apps**: per-app control.
- **Personal Context Index**: encrypted SQLite DB (FileVault VEK key).

### 5.3 تحديثات الأمان (9 نوفمبر 2026)

- macOS 27.2.1 (26B131)، 26.7.3 (25G342)، 15.8.3 (24H241).
- CVEs: Messages (CVE-2026-113960, 113961)، CoreUtils (113964, 113965)، AirPlay (113968)، rapportd (113969)، Bluetooth (113970)، brotli (111497).
- eMudhra CA revocation: 12 intermediate certs blocked in curl/git/CLI tools.

---

## 6. الأداء (Performance)

- **AirDrop transfers**: أسرع.
- **Network file browsing**: أسرع.
- **Safari start page**: تحميل أسرع.
- **Spotlight/Mail search**: ترتيب حسب الصلة.
- **Maps Flyover**: نماذج Visual Intelligence.

---

## 7. التوافق (Compatibility)

- **Apple Silicon فقط**: MacBook Neo 2026، MacBook Air AS 2020+، MacBook Pro AS 2020+، MacBook Pro PROLED XDR 2026، iMac AS 2021+، Mac mini AS 2020+، Mac Studio 2022+، Mac Pro AS 2023.
- **Intel**: غير مدعوم (آخر إصدار يدعم Intel: macOS 26 Tahoe).

---

## 8. التحديثات (Updates)

- **Stable**: System Settings → Software Update.
- **Developer Beta**: developer.apple.com (requires $99/year).
- **Public Beta**: beta.apple.com (free).
- **RSR**: Rapid Security Response (automatic security patches).
- **Build numbers**: 26B131 (27.2.1)، 25G342 (26.7.3)، 24H241 (15.8.3).

---

## 9. MDM & Enterprise

- **Declarative Device Management (DDM)**: JSON-based declarations.
- **MDM queries**: SecurityInfo، FileVaultStatus، SIPStatus، GatekeeperStatus، RSRStatus، InstalledProfiles.
- **Apple Business Manager**: ADE + Managed Apple IDs + Volume Purchase.
- **CIS Benchmark for macOS 27 (v3.0.0)**.

---

## 10. كيف يحاكي ثيم لينكس macOS 27

(راجع `docs/ui-design/linux-reference.md`)

### 10.1 واجهة المستخدم

- **Liquid Glass**: شفافية، انكسار، specular highlights، شريط تخصيص.
- **الأيقونات**: SF Symbols + multi-layered.
- **الخط**: SF Pro (أو Inter/Noto Sans Arabic).
- **الحركة**: Mission Control glass pane، window shadows.
- **شريط القوائم**: شفاف بالكامل.
- **Dock**: frosted background، translucent.

### 10.2 ما لا يمكن تكراره

- Secure Enclave، Notarization، Gatekeeper، PCC، RSR، Passkeys with SEP-bound keys.

---

## 🖼️ صور ووسائط

(راجع `docs/current-version/macos-27-golden-gate.md` — قسم "صور ووسائط")

---

## 🔗 مراجع

- Apple — macOS 27: https://www.apple.com/os/macos/
- What's new in macOS 27: https://support.apple.com/guide/mac-help/whats-new-in-macos-27-apd07d671600/mac
- macOS 27.2.1 Security Content: https://support.apple.com/en-us/149718
- XNU source: https://github.com/apple-oss-distributions/xnu
- Apple Platform Security Guide: https://support.apple.com/guide/security/welcome/web
- Private Cloud Compute: https://security.apple.com/blog/private-cloud-compute/

---

*آخر تحديث: 28 نوفمبر 2026 — متوافق مع macOS 27.2.1 Golden Gate (البناء 26B131)*