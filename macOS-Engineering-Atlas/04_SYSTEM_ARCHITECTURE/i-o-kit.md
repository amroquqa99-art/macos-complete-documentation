# `arch.i-o-kit` — I/O Kit

**السلوك الموثّق / Documented behavior.** IOKit واجهة C++ للسائق داخل XNU؛ DriverKit يعرّف سائقين في مساحة المستخدم على النظام. / IOKit is the kernel driver framework; DriverKit covers user-space drivers.

**رصد مرجعي / Reference fixture.** افصل اختبار سائق DriverKit عن سلوك I/O الداخلي. / Separate DriverKit tests from internal I/O Kit behavior.

**الأدلة / Evidence:** `arch.darwin`, `arch.driverkit-scope`. [سجل الأدلة / Registry](../SOURCES.json).
