# `visual.focus-indicator` — Focus Indicator

**السلوك الموثّق / Documented scope.** `NSView.focusRingType` يحدد نوع الحلقة ولا يرسمها لمجرد ضبط الخاصية في مكوّن مخصص. افصل حلقة التركيز عن اختيار الصف. / The property selects focus-ring behavior; setting it alone does not draw a custom view's ring. Focus is distinct from selection.

**التحقق على البناء المرجعي / Reference fixture.** انتقل بـTab، ثم بدّل النافذة واختبر الرسم تحت الإتاحة؛ سجّل التركيز الدلالي والبصري منفصلين. / Observe visual and semantic focus separately, including key-window changes.

**الأدلة / Evidence:** `visual.focus-ring-api`. [سجل المصادر / Claim registry](../SOURCES.json). القياسات على `26B131` معلّقة. / `26B131` measurements are pending.
