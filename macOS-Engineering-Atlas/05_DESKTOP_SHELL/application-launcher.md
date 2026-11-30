# `shell.application-launcher` — App entry points

**Contract / العقد.** دليل macOS 27 يوثق فتح التطبيقات من Dock وعرض التطبيقات وSpotlight وSiri وRecent Items وFinder/Applications. / The macOS 27 guide documents multiple app entry points, including an apps view.

**Boundaries / الحدود.** الطلب يتعلق بالتطبيق لا بإطار معيّن؛ فتح تطبيق قيد التشغيل قد يختلف عن بدء عملية جديدة، ويخضع تعيين Space لخيارات مستقلة. لا تفترض تسمية أو هندسة Launchpad القديمة. / Separate launch request and app activation from window and Space policy; do not assume old Launchpad behavior.

**Evidence and acceptance / الدليل والقبول.** `shell.app-entry-points`, `windows.spaces-routing`. `SHELL-09`: تحقّق من التطبيق المستهدف عبر أكثر من مدخل، وسجّل إن كان قيد التشغيل وأين انتهت النافذة. / Test equivalent app identity and record warm/cold launch separately.
