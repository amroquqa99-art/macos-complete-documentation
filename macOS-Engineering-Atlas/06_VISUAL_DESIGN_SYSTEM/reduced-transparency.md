# `visual.reduced-transparency` — Reduced Transparency

**السلوك الموثّق / Documented scope.** الإعداد يجعل بعض الخلفيات صلبة، وقد يغيّر مظهر Liquid Glass. لا تفترض أن المؤثرات كلها تُلغى. / The system makes some backdrops solid and may change glass appearance; not every effect is disabled.

**التحقق على البناء المرجعي / Reference fixture.** قارن لوحة فوق خلفية عالية التردد مع الإعداد مُعطّلًا ومفعّلًا؛ افصل Increase Contrast. / Use a patterned backdrop and control the contrast setting separately.

**الأدلة / Evidence:** `visual.display-settings`, `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## L07b — Accessibility is not one scalar

`visual.l07b-accessibility` distinguishes background obscuration, boundary emphasis and motion reduction. Record Reduce Transparency, Increase Contrast and Reduce Motion separately; compare all combinations without assuming a precedence. A fully opaque fallback in an independent Linux renderer is a design choice, not a measured macOS result.
