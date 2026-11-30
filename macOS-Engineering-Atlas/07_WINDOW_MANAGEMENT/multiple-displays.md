# `window.multiple-displays` — Windows on multiple displays

**Scope / النطاق:** display topology and window work areas / طوبولوجيا العرض ومساحات العمل.

| Aspect | العربية / English |
|---|---|
| Topology | دعم الشاشات الخارجية مرتبط بطراز Mac. يرسل AppKit `didChangeScreenParametersNotification` عند تغيير التهيئة؛ الإشعار لا يحتوي `userInfo`. / Support is model-specific; AppKit posts a configuration notification without a change payload. |
| Work area | أعد قراءة `NSScreen.visibleFrame`: يعتمد على الإعدادات، ويستبعد مناطق Dock وشريط القوائم المعروفة من العقد، وقد يحتفظ بمنطقة حافة مع الإخفاء التلقائي. / Refresh `visibleFrame`; it is settings-dependent and may reserve an auto-hide boundary. |
| Variants | `Displays have separate Spaces` يؤثر على إتاحة Dock وعلى Split View في الشاشات الأخرى. / Separate Spaces conditions Dock availability and secondary-display Split View. |
| Edge | فصل الشاشة وإعادتها: سجّل أين تُنقل النوافذ وأين تستقر، ولا تفترض شاشة استرداد أو سياسة لاستعادة موضع بعينه. / Capture relocation and do not assume fallback output or position restoration. |
| Translation | احسب خريطة الإخراج من قائمة حديثة، وميّز logical coordinates عن backing pixels. / Read fresh output state and keep logical coordinates separate from pixels. |
| Verification | `WIN-20`: قارن وضع الامتداد قبل الفصل وبعده، مع تسجيل `frame` و`visibleFrame` لكل شاشة. / Compare extended topology and window bounds before and after output removal. |

**Evidence / الدليل:** `windows.display-work-area`, `dock.display-availability`, `windows.split-setup`. Relocation and animation are unmeasured / إعادة الموضع والحركة غير مقاستين.
