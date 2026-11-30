# سيناريوهات الصوت / Sound fixtures

**الحالة / Status:** بروتوكولات غير منفّذة على `26B131`. كل حالة تحتاج حسابًا أو تطبيقًا اختباريًا وحالة ابتداء معروفة، وتُعاد القيم بعدها. راجع سجل المكوّن للأدلة والحدود. / Not run on `26B131`. Each fixture needs a named test account or app, a known starting state and a restore step; the component record carries the evidence and limits.

| ID | Setup and action / التهيئة والإجراء | Oracle / النتيجة التي تُفحص |
|---|---|---|
| `SND-01` | Compare speech, effects and unrelated playback under independent toggles. / اختبر تشغيل النطق مع مصدر ثابت قبل وبعد ducking ثم اختبر كتم المؤثرات منفصلًا. | Component `sound.accessibility-audio`: [record](../17_SOUND_DESIGN/accessibility-audio.md). / راجع السجل للأدلة والحدود. |
| `SND-02` | Compare the same sound while changing output and alert volume separately. / قارن نفس العينة مع تغيير مستوى واحد كل مرة؛ سجّل مقياس الالتقاط والمسار. | Component `sound.alert-sounds`: [record](../17_SOUND_DESIGN/alert-sounds.md). / راجع السجل للأدلة والحدود. |
| `SND-03` | Compare paths before/after output change and disconnect; fallback remains exploratory. / ابدأ تشغيل عينة اختبار، بدّل إلى جهاز مصرح به ثم افصله، وسجّل المسار الاحتياطي إن ظهر. | Component `sound.device-audio-routing`: [record](../17_SOUND_DESIGN/device-audio-routing.md). / راجع السجل للأدلة والحدود. |
| `SND-04` | Hold Focus and style fixed; compare audio and visual delivery separately. / ثبّت Focus ونوع التنبيه، وبدّل صوت التطبيق وقارن التسجيل والواجهة مستقلين. | Component `sound.notifications`: [record](../17_SOUND_DESIGN/notifications.md). / راجع السجل للأدلة والحدود. |
| `SND-05` | Capture on/off recordings across equivalent starts; log hardware and distinguish cold boot from restart. / سجّل مقارنة تشغيل وإيقاف بصوت خارجي مضبوط، ومهلة القفل والبدء دون افتراض زمن ثابت. | Component `sound.startup-chime`: [record](../17_SOUND_DESIGN/startup-chime.md). / راجع السجل للأدلة والحدود. |
| `SND-06` | Move and restore a disposable item, comparing the setting on/off; do not empty Trash. / انقل ملفًا اصطناعيًا ثم أعده؛ قارن إعداد مؤثرات الواجهة دون إفراغ السلة. | Component `sound.trash-sound`: [record](../17_SOUND_DESIGN/trash-sound.md). / راجع السجل للأدلة والحدود. |
| `SND-07` | Test the four preference/modifier combinations away from minimum or maximum volume. / جرّب تغييرًا واحدًا في المنتصف لكل حالة تشغيل وإيقاف، مع Shift وبدونه، وافصل HUD عن الصوت. | Component `sound.volume-feedback`: [record](../17_SOUND_DESIGN/volume-feedback.md). / راجع السجل للأدلة والحدود. |
