# Dock — macOS-to-Linux Engineering Translation

هذا التصميم مستقل وحالته `INFERRED`. / This is an independent candidate design (`INFERRED`). See the [macOS record](../05_DESKTOP_SHELL/dock.md) for evidence about the reference.

| Feature | Feasibility class | Design boundary / حدود التنفيذ |
|---|---|---|
| Launcher and pinned items / المشغّل والمثبّتات | Standalone app | Use desktop entries for launch and keep pinned order as independent state. / استخدم Desktop Entries وافصل ترتيب التثبيت عن حالة التشغيل. |
| Magnification, bounce and appearance / التكبير والارتداد والمظهر | Direct within owned surface | Render owned tiles; leave backdrop-dependent effects behind a compositor capability. / ارسم البلاطات محلياً ولا تفترض الوصول إلى خلفية النوافذ. |
| Edge reveal and work-area reservation / الحافة وحجز مساحة العمل | Shell/compositor integration | Use a GNOME Shell extension on a pinned release, or a layer-shell surface where supported; map policies per output. / ثبّت إصدار GNOME أو اختبر دعم Layer Shell واضبط السياسة لكل شاشة. |
| Foreign window list, focus and restore / النوافذ الخارجية | Shell/compositor integration | Standard [`xdg-shell`](https://github.com/wayland-mirror/wayland-protocols/blob/main/stable/xdg-shell/xdg-shell.xml) describes client-owned toplevels; it is insufficient for listing and controlling all windows. Use a supported shell integration or explicitly disable the controls. / يتطلب قائمة نوافذ وصلاحيات يوفرها المضيف. |
| Dock tile badges / الشارات | Framework or service for participating clients | Define a small shell-facing adapter with identity and stale-state removal; AppKit clients are outside its scope. / حدّد هوية الناشر واحذف الحالة القديمة عند خروجه. |
| Genie-style minimize into another surface | Compositor change or supported shell effect | The prototype needs live surface animation and a target tile rectangle; fall back to the host minimize behavior if unavailable. / يحتاج إلى مستطيل الهدف وسطح نافذة متحرك؛ استخدم التصغير المحلي عند غياب الدعم. |
| VoiceOver equivalence / مكافئ VoiceOver | Cannot reproduce fully | Expose logical items and actions via the platform accessibility stack; validate with Orca plus keyboard. / اعرض العناصر والإجراءات واختبر قارئ الشاشة والتنقل بلوحة المفاتيح. |

## Clean-room magnification / نموذج تكبير مستقل

Use stable unmagnified centers \(c_i\) and pointer coordinate \(p\) on the Dock's primary axis. Choose a configurable support radius \(R>0\) and gain \(G\geq 0\) as implementation parameters. No Apple values are assumed.

استخدم مراكز غير مكبّرة ثابتة \(c_i\) وإحداثي المؤشر \(p\) على المحور الطولي. نصف القطر \(R\) والكسب \(G\) خياران للتنفيذ وليسا قياساً من macOS.

```text
for each tile i:
    distance = min(abs(p - base_center[i]) / radius, 1)
    weight = (1 - distance²)²
    target_scale[i] = 1 + gain * weight

compose scaled rectangles in baseline order with nonnegative gaps
reserve room for growth or clamp gain when the row would exceed its output
use the same committed rectangles for drawing and hit testing
```

The kernel is symmetric and returns to scale 1 at the support boundary with zero slope. Recompute from the latest pointer coordinate on reversal. For reduced motion, snap to the resolved target or disable magnification while retaining focus feedback; coordinate that policy with the host settings.

الدالة متناظرة وتعود إلى الحجم الأصلي بميل صفري عند نهاية المجال. عند انعكاس الاتجاه يُعاد الحساب من موضع المؤشر الحالي. في وضع تقليل الحركة، اختبر انتقالاً فورياً أو تعطيل التكبير مع بقاء تمييز التركيز، وفق سياسة البيئة المضيفة.

[مثال HTML مستقل / Standalone HTML demo](../26_INTERACTIVE_EXAMPLES/dock-magnification.html) — افتح الملف محلياً لتحريك المؤشر الافتراضي؛ المثال يعرض معاملات القياس فقط. / Open locally to move the simulated pointer; this demonstrates the scale function only.

**Acceptance / القبول:** verify ordering, output bounds, agreement between drawing and hit testing, stable logical keyboard traversal, and fallbacks when no foreign-window integration exists. Visual similarity requires calibrated captures; behavioral similarity requires matched event traces; functional similarity requires passing tasks; architecture comparison describes dependencies and trust boundaries separately. Use original icons and fonts or assets with explicit redistribution permission.

تحقّق من ترتيب البلاطات وعدم خروجها من الشاشة وتطابق العرض مع النقر وسلوك لوحة المفاتيح، ومن عمل البديل عند غياب تكامل النوافذ. قارِن الشكل باللقطات والسلوك بالمسارات والوظيفة بإنجاز المهام والمعمارية بحدود المسؤولية. استخدم أصولاً أصلية أو مرخّصة لإعادة التوزيع.
