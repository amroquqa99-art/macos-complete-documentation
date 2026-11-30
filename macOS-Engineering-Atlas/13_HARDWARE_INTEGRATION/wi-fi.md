# `hw.wi-fi` — Wi-Fi

**السلوك الموثّق / Documented behavior.** معروف، متصل، ومدى توفر الإنترنت أو DNS حالات منفصلة. Auto-Join خيار لكل شبكة. / Known network, association and connectivity are independent.

**رصد مرجعي / Reference fixture.** سجّل الشبكة الحالية، واستخدم شبكة اختبار معزولة بدون إنترنت في تجربة منفصلة، وسجّل حالتي الاتصال والتوافر. أعِد الاتصال بالشبكة السابقة. / Record the current network, use an isolated no-uplink test network in a separate run, then rejoin the prior network.

**الأدلة / Evidence:** `service.wifi`. [سجل الأدلة / Registry](../SOURCES.json).
