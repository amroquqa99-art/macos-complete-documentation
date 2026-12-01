# `shell.lock-screen` — Lock Screen

**Contract / العقد.** الطلب الفوري من Apple Menu أو Hot Corner معدّة أو مفتاح مدعوم. يصف الدليل فتح الجلسة بكلمة مرور، أو Touch ID أو Apple Watch عند الدعم. مهلة طلب كلمة المرور بعد الخمول إعداد مستقل. / Explicit lock entry and supported unlock methods are distinct from idle password timing.

**Boundaries / الحدود.** تشغيل Screen Saver أو إطفاء الشاشة لا يثبت حالة المصادقة. سجّل عرض رسالة القفل وظهور المطالبة واستعادة الجلسة كلًا على حدة؛ لا تعمّم دعم وسائل الفتح بين الأجهزة أو حالات الإقلاع. / Distinguish the display, saver and lock authority; device-based unlock has prerequisites.

**Evidence and acceptance / الدليل والقبول.** `shell.lock-unlock`. `SHELL-15`: اقفل حساب اختبار عبر القائمة ثم افتحه بالمسار المدعوم، وراقب استمرار الجلسة دون تخزين بيانات المصادقة. / Compare explicit lock/unlock with the idle path using a test session.

## G27-12 — Lifecycle and resource contracts (partial)

- `g27-12.lock`: Indexed rolling guide; direct request HTTP 429. Lock Screen settings include login-window power buttons and login accessibility options.
- `g27-12.keys`: Indexed rolling Apple shortcut article. Control-Command-Q locks the screen; Option selection of logout, shutdown or restart bypasses the confirmation dialog.

[Lifecycle handoff](../G27_12_LIFECYCLE_POWER.md). Indexed evidence and independent candidate contract only; no host binding or measured reference behavior.
