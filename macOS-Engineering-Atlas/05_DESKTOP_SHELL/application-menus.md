# `shell.application-menus` — Application menus

**Contract / العقد.** تظهر قائمة التطبيق بجوار Apple Menu ويتقدّمها اسم التطبيق النشط. يستطيع AppKit الوصول إلى القائمة عبر `NSApplication.mainMenu` أو استبدالها؛ File وEdit وWindow أمثلة تتغير حسب التطبيق. / The active app provides commands beside the Apple menu; AppKit reads or replaces its `mainMenu`.

**Boundaries / الحدود.** افصل هوية التطبيق النشط عن نافذة `key` وعن الترتيب المرئي. سجّل تفعيل أو تعطيل كل أمر في سياقه؛ لا تفترض أن File أو Edit متطابقتان بين التطبيقات. / Track activation, key window and stacking separately. Record command availability in context.

**Evidence and acceptance / الدليل والقبول.** `shell.app-main-menu`, `windows.app-and-window-identity`. `SHELL-01`: قارن تسميتين ومجموعتي أوامر بعد تبديل التطبيق؛ افحص أيضًا تطبيقًا يبقى نشطًا بلا نافذة إذا كانت سياسته تسمح. / Compare app names and command sets on activation; separately observe a supported no-window case.
