# `edge.screen-size-and-accessibility` — Screen Size and Accessibility

**السلوك الموثّق / Documented behavior.** تغيّر مساحة العرض أو Zoom ليسا مترادفين؛ وصول لوحة المفاتيح لمستهدف قد يختلف عن ظهوره في اللقطة. / Display work area and accessibility zoom differ; visible geometry and keyboard reachability need separate checks.

**رصد مرجعي / Reference fixture.** سجّل حالة إعدادات الإتاحة الابتدائية، واختبر حوارًا طويلًا على مساحة صغيرة، ثم أعده مع Zoom وFull Keyboard Access؛ سجّل الوصول إلى الإلغاء والتأكيد. أعِد كل إعداد إلى حالته الابتدائية. / Record the initial accessibility state, verify reachability of Cancel and Confirm with and without Zoom and Full Keyboard Access, then restore both settings.

**الأدلة / Evidence:** `windows.display-work-area`, `ax.zoom-options`, `ax.keyboard-access`. [سجل الأدلة / Registry](../SOURCES.json).
