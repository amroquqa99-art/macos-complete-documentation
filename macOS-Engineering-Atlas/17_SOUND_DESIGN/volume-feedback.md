# `sound.volume-feedback` — Volume Feedback

**السلوك الموثّق / Documented behavior.** يمكن تشغيل التغذية السمعية عند تغيير الصوت؛ توثّق Apple أن Shift يعكس الحالة مؤقتًا على لوحات مفاتيح مناسبة. / The preference controls playback when volume changes; Shift can temporarily invert it where volume keys are available.

**رصد مرجعي / Reference fixture.** جرّب تغييرًا واحدًا في المنتصف لكل حالة تشغيل وإيقاف، مع Shift وبدونه، وافصل HUD عن الصوت. / Test the four preference/modifier combinations away from minimum or maximum volume.

**الأدلة / Evidence:** `sound.alert`, `sound.settings`. [سجل الأدلة / Registry](../SOURCES.json).
