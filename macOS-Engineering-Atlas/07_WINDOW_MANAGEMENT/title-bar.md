# `window.title-bar` — Title bar

**Scope / النطاق:** AppKit visibility and configurable desktop actions / إظهار العنوان وإجراءات سطح المكتب القابلة للتخصيص.

| Aspect | العربية / English |
|---|---|
| Appearance | `titleVisibility` افتراضيًا `visible` في AppKit؛ Sheet لا تعرض عنوانًا مهما كان الإعداد. / AppKit defaults to `visible`; a sheet never displays its title. |
| Input | إجراء النقر المزدوج قابل للاختيار: Fill أو Zoom أو Minimize أو No Action. سحب شريط العنوان مدخل نقل للنوافذ القابلة للنقل. / Double-click is configurable; dragging the bar can move eligible windows. |
| Edge | إخفاء النص لا يثبت غياب عناصر التحكم أو زوال ملكية التركيز. مناطق السحب عند دمج Toolbar غير مقاسة. / Do not infer control presence or key eligibility from title text alone. |
| Translation | نمذج حالة العنوان وإجراء النقر وحدود السحب كخصائص مستقلة. / Separate text visibility, action mapping and drag hit region. |
| Verification | `WIN-15`: بدّل الإجراءات الأربعة على نفس نافذة الاختبار وقارن إطارها وحالتها؛ اعرض Sheet بعنوان مضبوط. / Compare all four actions and verify a configured sheet title remains hidden. |

**Evidence / الدليل:** `windows.title-visibility`, `windows.title-bar-actions`, `apple.windows.guide`.
