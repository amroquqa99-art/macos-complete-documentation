# Liquid Glass — مادة التصميم الجديدة

> دليل شامل لمادة Liquid Glass في macOS 27 Golden Gate: كيفية عملها، مكوناتها، المتغيرات، التخصيص، والتأثير على تجربة المستخدم.

## 1. ما هي Liquid Glass؟

Liquid Glass هي مادة شفافة وزجاجية تُظهر تفاعلها مع الضوء والبيئة، وتُظهر انعكاسًا وانكسارًا للضوء كما في الواقع. في macOS 27 Golden Gate، هي المادة الأساسية التي تُستخدم في:

- **شريط القوائم** (Menu Bar)
- **أشرطة الأدوات** (Toolbars)
- **الجانب الجانبي** (Sidebars)
- **النوافذ** (Windows)
- **الأزرار** (Buttons)
- **العناصر التفاعلية** (Interactive elements)

## 2. كيفية عمل Liquid Glass

### 2.1 Lensing (العدسة)
- **العدسة** هي ظاهرة انحراف الضوء الناتج عن الشفافية، وتُحاكي تجربة الاستخدام الفعلي للزجاج في الطبيعة.
- عند تمرير المحتوى تحت العنصر، يتغير الانعكاس والتلاشي لتُظهر العمق.

### 2.2 Adaptive Appearance (التكيف)
- **Light/Dark Adaptation**: العنصر يتحول تلقائيًا إلى نسخة أخف أو أغمق بناءً على خلفية المحتوى.
- **Opacity Slider**: شريط مخصص لتخصيص مستوى الشفافية (من "Ultra-clear" إلى "Tinted").

## 3. مكونات Liquid Glass

| الطبقة | الوظيفة |
|---|---|
| **الطبقة الأساسية** | تتفاعل مع الخلفية (الظلال، الانعكاس، التباين) |
| **طبقة التصفية** | تتحكم في التباين والشفافية بناءً على الخلفية |
| **طبقة التزجيج** | تخلق العمق والعمق البصري |
| **طبقة التزينة** | تتحكم في التزينة (tinting) من الألوان المحيطة |

## 4. المتغيرات (Variants)

| المتغير | الخصائص | الاستخدام المثالي |
|---|---|---|
| **Regular** | متكيف، شفاف، يدعم التبديل light/dark، يدعم أي حجم | معظم العناصر (شريط القوائم، الأزرار، الجوانب) |
| **Clear** | دائمًا شفاف، لا يتكيف، يحتاج طبقة دimming لتجنب مشاكل التباين | العناصر التي تقع فوق محتوى غني بصريًا (الصور، الفيديوهات) |

> **ملاحظة**: المتغيرين لا يُخلطان معًا؛ كل عنصر يستخدم متغيرًا واحدًا فقط.

## 5. التخصيص (Customization)

### 5.1 شريط تخصيص الشفافية (Slider)
- **الموقع**: إعدادات النظام → "Appearance" → "Liquid Glass slider".
- **الخيارات**: 
  - **Ultra-clear** (أقصى شفافية)
  - **Middle** (افتراضي)
  - **Tinted** (أقصى تبييض)

### 5.2 تفعيل/إيقاف الشفافية
- **Reduce transparency**: إعداد في "Accessibility" → "Display" → "Reduce transparency" لتقليل شفافية Glass.
- **Increase contrast**: تفعيل "Increase contrast" في "Accessibility" لضمان وضوح النصوص على Glass.

## 6. التوافق مع التصميم

- **العناصر التي لا يجب تطبيق Liquid Glass عليها**: 
  - **العناصر المتداخلة** (Stacking) — تجنّب وضع Glass فوق Glass.
  - **العناصر الصغيرة جداً** (مثل أيقونات صغيرة جدًا) — قد لا تكون واضحة.
- **التحسينات**: 
  - **تعديل حجم العنصر** — عند توسيع العنصر (مثل عرض قائمة من شريط أدوات) يتغير سلوك Glass (أعمق ظل، انعكاس أقوى).

## 7. أمثلة من Apple

- **Dock**: في macOS 27، Dock له شفافية جزئية مع تدرجات، لكنه لا يُطبق Glass على العناصر الداخلية (مثل أيقونات التطبيقات) — تُستخدم ألوان عادية.
- **Sidebars**: في macOS 27، sidebars أصبحت "edge-to-edge" (من الحافة إلى الحافة) مع تأثيرات انعكاس.

## 🖼️ صور ووسائط (Images & Media)

| الوصف | الصورة |
|---|---|
| macOS Tahoe 26 — Hero (Liquid Glass) | ![Hero](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-hero-250609_big.jpg.large.jpg) |
| macOS Tahoe 26 — Lock Screen | ![Lock Screen](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Lock-Screen-250609_big.jpg.large.jpg) |
| macOS Tahoe 26 — Control Center | ![Control Center](https://www.apple.com/newsroom/images/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/article/Apple-WWDC25-macOS-Tahoe-26-Control-Center-250609_big.jpg.large.jpg) |

### 🎬 فيديوهات

| الموضوع | الرابط |
|---|---|
| WWDC 2025 — Meet Liquid Glass | https://developer.apple.com/videos/play/wwdc2025/219/ |
| WWDC 2025 — Build an AppKit app with the new design | https://developer.apple.com/videos/play/wwdc2025/310/ |

## 8. المراجع

- WWDC 2025 — WWDC25 — Liquid Glass: https://developer.apple.com/videos/play/wwdc2025/219/
- Apple Support — Liquid Glass: https://support.apple.com/guide/macos-help/mh-mac-28f8d8f8c3d3/mac

---

## 9. روابط سريعة

- [Liquid Glass Slider Settings](https://support.apple.com/guide/macos-help/mh-mac-28f8d8f8c3d3/mac)
- [Accessibility — Reduce Transparency](https://support.apple.com/guide/macos-help/mh-mac-28f8d8f8c3d3/mac)
- [Human Interface Guidelines — Liquid Glass](https://developer.apple.com/design/human-interface-guidelines/designing/glass/)