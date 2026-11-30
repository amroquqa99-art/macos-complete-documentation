# `hw.display-scaling` — Display Scaling

**السلوك الموثّق / Documented behavior.** الدقة المختارة والمقياس المنطقي والبكسلات الفعلية قيم مختلفة. لا تفترض أن اختيار مساحة أكبر يغيّر قياس اللوحة. / Selected mode, logical coordinates and backing pixels are different concepts.

**رصد مرجعي / Reference fixture.** سجّل الوضع الابتدالي، وبدّل دقةً مدعومة، وسجّل إطار الشاشة ومقياسها ومقاس عينة مرسومة. أعِد الوضع الابتدائي بعد الرصد. / Record the initial mode, switch to a supported mode, capture frame, backing scale and pixel footprint, then restore the initial mode.

**الأدلة / Evidence:** `hw.displays`, `hw.backing-scale`. [سجل الأدلة / Registry](../SOURCES.json).
