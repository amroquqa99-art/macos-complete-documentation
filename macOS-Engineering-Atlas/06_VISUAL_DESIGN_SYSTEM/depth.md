# `visual.depth` — Depth

**السلوك الموثّق / Documented scope.** المواد تساعد على فصل المقدمة والخلفية وإظهار البنية. ذلك لا يثبت ترتيبًا عامًا لمستويات WindowServer. / Material layering distinguishes foreground and background but does not expose compositor stack levels.

**التحقق على البناء المرجعي / Reference fixture.** افحص UIKit/AppKit/SwiftUI ضمن منصتها كل على حدة، وقِس التداخل في مثال macOS محدد. / Keep examples platform-scoped and observe overlap in a named macOS fixture.

**الأدلة / Evidence:** `visual.material-usage`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
