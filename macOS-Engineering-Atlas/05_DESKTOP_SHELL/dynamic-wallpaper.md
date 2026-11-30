# `shell.dynamic-wallpaper` — Dynamic Wallpaper

**Contract / العقد.** فئة Dynamic Wallpapers تتغير إضاءتها حسب وقت اليوم في الموقع الحالي؛ قد يُعرض خيار ثابت فاتح أو داكن. لا تخلط ذلك مع Aerials التي تتحرك عند القفل والفتح، أو Shuffle Aerials التي تتبدل وفق فترة. / Use distinct policies for time-of-day, lock/unlock aerial motion and interval shuffles.

**Boundaries / الحدود.** الدليل لا يبين خوارزمية الشروق أو fallback بدون موقع ولا حدود الأوقات. لا تغيّر ساعة جهاز الإنتاج لاختبارها؛ وثّق الساعة والمنطقة في جهاز معزول أو اجمع عينات على مدار اليوم. / Solar calculation, missing-location fallback and thresholds remain unverified.

**Evidence and acceptance / الدليل والقبول.** `shell.wallpaper-kinds`. `SHELL-11`: قارن اختيارًا ديناميكيًا وخيارًا ثابتًا في الظروف نفسها، وسجّل المرحلة والموقع المصرّح به دون معلومات شخصية غير لازمة. / Compare timed and static variants, recording only the required fixture data.
