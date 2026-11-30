# `edge.restore-window-position` — Restore Window Position

**السلوك الموثّق / Documented behavior.** تحدد هوية الاستعادة النافذة المرشحة؛ اختلاف الشاشات قد يغير الهندسة المتاحة، وخوارزمية التصحيح غير مقاسة. / Restoration identity and available display geometry are separate; frame correction is unmeasured.

**رصد مرجعي / Reference fixture.** احفظ نافذة اختبار على شاشة ثانوية وأعد فتحها بعد فصل الشاشة؛ سجّل إمكانية الوصول للشريط والعناصر. / Restore after removing the previous output and record whether title and controls remain reachable.

استخدم [`WIN-21`](../25_TEST_SCENARIOS/window-management.md) لمقارنة تشغيلين منفصلين لهما نفس الوثيقة ومعرّف الاستعادة: أعد إطلاق التطبيق مرة مع بقاء الشاشة، ثم أعد التجربة بعد فصلها أثناء توقف التطبيق. سجّل أول إطار يظهر وإطارًا لاحقًا بعد استقرار العرض، دون افتراض عدد إطارات أو مهلة ثابتة. سجّل استعادة المستند، واستعادة هندسة النافذة، وإمكانية الوصول إليها كنتائج مستقلة. أما فصل الشاشة والتطبيق ما زال قيد التشغيل فله [تجربة أخرى](display-disconnect.md).

Use `WIN-21` to compare two independent runs with the same document and restoration identifier: relaunch once with the display still attached, then repeat with the display removed while the app is stopped. Record the first visible frame and a later settled frame without assuming a frame count or timeout. Report document restoration, frame restoration and reachability independently. Live display removal has a separate fixture.

**الأدلة / Evidence:** `windows.restore-identity`, `windows.display-work-area`. [سجل الأدلة / Registry](../SOURCES.json).
