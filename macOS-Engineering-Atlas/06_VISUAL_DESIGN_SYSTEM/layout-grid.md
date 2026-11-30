# `visual.layout-grid` — Layout Grid

**السلوك الموثّق / Documented scope.** SwiftUI `Grid` يحسب الصفوف والأعمدة معًا ويطبق المحاذاة والتباعد على الخلايا؛ هذا ليس قياس شبكة Finder أو Dock. / SwiftUI Grid aligns cells across rows and columns; it does not specify a shell grid.

**التحقق على البناء المرجعي / Reference fixture.** استعمل عنصرًا أعرض في صف، وقارن أعمدة الصفين في عرض RTL وLTR. / Place a wider item in one row and compare shared column alignment in both directions.

**الأدلة / Evidence:** `visual.grid-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
