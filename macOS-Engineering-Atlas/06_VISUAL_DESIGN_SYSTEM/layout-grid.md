# `visual.layout-grid` — Layout Grid

**السلوك الموثّق / Documented scope.** SwiftUI `Grid` يحسب الصفوف والأعمدة معًا ويطبق المحاذاة والتباعد على الخلايا؛ هذا ليس قياس شبكة Finder أو Dock. / SwiftUI Grid aligns cells across rows and columns; it does not specify a shell grid.

**التحقق على البناء المرجعي / Reference fixture.** استعمل عنصرًا أعرض في صف، وقارن أعمدة الصفين في عرض RTL وLTR. / Place a wider item in one row and compare shared column alignment in both directions.

**الأدلة / Evidence:** `visual.grid-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.

## G27-18 — Visual reference and measurement

- `g27-18.layout`: Apple HIG emphasizes hierarchy, alignment, grouping, progressive disclosure and adaptive resizing. macOS guidance warns against placing critical controls at the bottom edge where windows may be moved offscreen.
- `g27-18.backing-scale`: AppKit exposes conversion between window points and backing pixels. backingScaleFactor is 2.0 for high-resolution scaled modes and 1.0 otherwise, but is not physical pixel density and should not drive layout calculations.
- `g27-18.catalog-index`: The external catalog is useful for discovering Apple HIG component, foundation, pattern and technology names, but each entry must be verified against current Apple primary sources.

[Visual reference registry](../23_DESIGN_TOKENS/g27-18-visual-reference-registry.json) · [Measurement protocol](../23_DESIGN_TOKENS/g27-18-measurement-protocol.json). All image links remain uncalibrated unless explicitly stated.
