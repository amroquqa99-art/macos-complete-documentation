# `edge.backdrop-appearance` — Backdrop Appearance

**السلوك الموثّق / Documented behavior.** المادة ومظهر الواجهة يؤثران في الخلفية المرئية؛ لون بكسل واحد لا يكفي لاستنتاج مادة أو خوارزمية. / Material and appearance affect the displayed backdrop; a pixel sample alone does not identify either algorithm.

**رصد مرجعي / Reference fixture.** سجّل المظهر الابتدائي، وثبّت المادة وقارن خلفيتين، ثم بدّل فقط المظهر في تجربة منفصلة وسجّل فرق القراءة. أعِد المظهر. / Record the initial appearance, vary backdrop with material fixed, then switch appearance in a separate run and restore it.

**الأدلة / Evidence:** `visual.material-usage`, `visual.appearance-modes`. [سجل الأدلة / Registry](../SOURCES.json).
