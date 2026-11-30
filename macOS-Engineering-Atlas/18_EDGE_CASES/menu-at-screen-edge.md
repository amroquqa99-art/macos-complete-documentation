# `edge.menu-at-screen-edge` — Menu at Screen Edge

**السلوك الموثّق / Documented behavior.** قد يعيد AppKit وضع قائمة pull-down عندما تضيق المساحة، دون نشر إزاحة ثابتة لكل نوع قائمة. / A pull-down menu can be repositioned to fit; the documented behavior does not define universal offsets for all menu types.

**رصد مرجعي / Reference fixture.** ضع نفس القائمة قرب كل حد وفي وسط الشاشة، وسجّل موضعها النهائي وإمكان الوصول للعناصر. / Compare final placement and item reachability at all edges and center.

**الأدلة / Evidence:** `edge.menu-fit`, `windows.display-work-area`. [سجل الأدلة / Registry](../SOURCES.json).
