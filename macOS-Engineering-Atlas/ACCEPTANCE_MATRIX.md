# مصفوفة القبول / Acceptance matrix

كل بند له دليل قابل للفحص. نسبة التغطية تخص التهيئات المسجلة فقط. / Each gate needs inspectable evidence. Coverage applies only to declared fixtures.

| Gate | Proof / الدليل | Current state / الحالة |
|---|---|---|
| Identity and discovery / الهوية والاكتشاف | Unique IDs and valid record paths / معرّفات فريدة ومسارات صحيحة | Catalog checked; completeness not established / الفهرس مفحوص، الشمول غير مثبت |
| Behavior / السلوك | Match real and model event traces, including interruption / مقارنة مسارات النظام والنموذج | Dock model traces only / فحص نموذج Dock |
| Visual and motion / الشكل والحركة | Calibrated assets and frame series from the reference build / وسائط وإطارات معايرة | No captured reference fixture / لا عينة من البناء |
| Sources / المصادر | Every material claim has a scoped evidence entry / لكل ادعاء دليل محدد النطاق | Registry references checked; claim completeness requires review / مراجع السجل مفحوصة |
| Implementation / إعادة التنفيذ | Named dependencies, fallback and passing target scenarios / تبعيات وبدائل وسيناريوهات ناجحة على الهدف | Dock proposal only / مقترح Dock |
| Independent review / المراجعة المستقلة | Reviewer findings, corrections and rerun results / نتائج مراجعة مستقلة وتصحيحات | Pending / معلّقة |

التقارير الثمانية في [Verification Reports](27_VERIFICATION_REPORTS/README.md). / See the eight separate verification reports.

## G27-24 security/privacy gate

| Gate | Proof / الدليل | Current state / الحالة |
|---|---|---|
| Security and privacy behavior | 53 version-scoped fixtures for consent, denial, recovery, indicators, boot policy, firewall, Lockdown Mode and Full Disk Access | 53 defined; 47 stable-scope, 1 synthetic-only, 4 beta-only, 1 policy-review-only; **0 executed, 0 accepted**. Requires disposable Mac reference and separately validated Fedora target. |
| Least privilege | Resource-scoped access, no default Full Disk Access, visible activity and revocation | Architecture policy documented; native permission prompts and target portal state not measured. |
