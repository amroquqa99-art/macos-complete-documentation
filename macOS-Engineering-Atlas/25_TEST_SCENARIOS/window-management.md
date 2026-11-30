# حالات اختبار إدارة النوافذ / Window-management fixtures

**الحالة / Status:** بروتوكول غير منفّذ على `26B131`. سجّل المتغيرات في [النظام المرجعي](../02_REFERENCE_SYSTEM.md)، واستخدم نوافذ اختباريّة بأسماء ثابتة `A`, `B`, `C`. لا تغيّر إعدادات الحساب الاعتيادي؛ استخدم حساب اختبار وأعد القيم بين الحالات. / Not run on `26B131`. Record the reference-system axes, use named test windows and restore fixture settings between cases.

| ID | Setup and action / التهيئة والإجراء | Oracle / النتيجة التي تُفحص |
|---|---|---|
| `WIN-01` | AppKit fixture: `windowShouldClose` denies A; trigger `performClose`, retry with approval. / ارفض الإغلاق ثم اسمح به. | A remains after denial and disappears after approval; report alert observation separately. / تبقى A بعد الرفض وتزول بعد القبول؛ سجّل التنبيه مستقلاً. |
| `WIN-02` | Last window A; run once with last-close policy false, once true with termination accepted, once true with termination declined. / بدّل سياسة آخر نافذة وقبول الإنهاء. | Window closes in all three cases; app stays/exits/stays. Also test with a separate `NSPanel`. / نافذة مغلقة، والتطبيق يبقى/ينهي/يبقى. |
| `WIN-03` | Same display, explicitly non-auto-hidden Dock; apply Fill, then independently apply AppKit Zoom with a standard frame smaller than work area. / ثبّت Dock وحدد إطار Zoom قياسيًا مختلفًا. | Compare frame and workspace IDs. Fill and Zoom must have distinguishable outcomes in this fixture. / قارن الإطار وSpace؛ يجب أن تكون النتيجتان مختلفتين في هذه التهيئة. |
| `WIN-04` | Invoke edge tiling, then use green button Full Screen in a separate run. Repeat with side Dock. / قارن تبليط الحافة وFull Screen مع Dock جانبي. | Tiled frame remains in desktop Space; Full Screen is represented in Spaces bar. / التبليط يبقى على سطح المكتب وFull Screen يظهر في Spaces bar. |
| `WIN-05` | Pair supported A/B in Split View; detach A via Move Window to Desktop; repeat from a new pair with B. / افصل كل طرف على حدة. | Moved side is on desktop, survivor is full screen in its own Space. Capture focus and Space identity separately as exploratory observations. / الطرف الآخر بملء الشاشة؛ هوية Space والتركيز ملاحظتان مستقلتان. |
| `WIN-06` | Create desktop Space B; move a window to B and delete B. / انقل نافذة إلى سطح عمل واحذفه. | Window survives in an existing Space; no predetermined destination. / تبقى النافذة في Space موجودة، دون توقع وجهة بعينها. |
| `WIN-07` | Enable Stage Manager with separate Spaces; group A/B, activate C, return to A/B; run both per-app window modes. / أعد تجربة التجميع في وضعي عرض النوافذ. | Record group membership, visible windows and settings separately. / افصل العضوية عن النوافذ المرئية والإعداد. |
| `WIN-08` | Repeat WIN-04/05 with Reduce Motion on and off; disconnect secondary display after settling. / قارن تقليل الحركة وفصل الشاشة الثانية. | Exploratory: capture endpoint, focus and frame timing. No parity threshold until reference captures exist. / قياس استكشافي دون سماحية تطابق مفترضة. |

احتفظ بأحداث الإدخال وأوقات الإطارات والحدود ومعرّفات النوافذ ومساحات العمل وأي اختلاف عن الدليل. / Save input events, frame times, geometry, window/space identities and deviations from the guide.
