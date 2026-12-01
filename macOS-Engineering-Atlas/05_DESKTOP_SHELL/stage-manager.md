# `shell.stage-manager` — Stage Manager

| Fields | العربية / English |
|---|---|
| 1–5: identity, purpose, location, history | إدارة مجموعات النوافذ من Control Center أو Desktop & Dock؛ تاريخ الفروق مؤجل. / Group windows through Stage Manager; toggle via Control Center or Desktop & Dock. |
| 6–9: visuals | نافذة العمل في الوسط ومؤخرًا التطبيقات على اليسار وفق الدليل. لا قياسات للبطاقات أو تعديل RTL. / Active group centered and recent items at the left in Apple’s guide; dimensions and RTL behavior unmeasured. |
| 10–14: states, transitions, I/O | تبديل مجموعة، سحب تطبيق من اليسار للإضافة أو إليه للإزالة، ترتيب النوافذ المتداخلة. يمكن إخفاء العناصر الحديثة وإظهارها بالحافة. / Switch, group or ungroup; recent-app strip can hide and reveal at the edge. |
| 15–16: motion, sound | رسوم التصغير للجانب وزمن التبديل والإلغاء والصوت غير مقاسة. / Strip animation, switching delay, cancellation and audio unmeasured. |
| 17–19: dependencies, relations, APIs | `shell.spaces`, `shell.control-center`, `app.system-settings`; لا API عامة لتكوين مجموعات النظام مدروسة هنا. / Separate Spaces settings and shell UI are involved; no grouping API established. |
| 20–23: edges, preferences, AX, variants | يتطلب Separate Spaces عند تعذّر تشغيله. قارن All at Once وOne at a Time، واختبر تحويل مجموعة أو تبديل نافذة عبر لوحة المفاتيح وVoiceOver. / Compare both per-app window modes and assistive-tech paths; verify the setup prerequisite. |
| 24–25: implementation | امنح كل مجموعة هوية مستقلة، ولا تخلط المجموعة بالـ workspace. / Model group identity independently from workspace membership. |
| 26–29: evidence, tests, acceptance, sources | `windows.stage-groups`, `apple.stage-manager.guide`. جمّع A وB ثم بدّل إلى C وعُد؛ افحص المجموعة ووضع العرض. / Group A/B, switch to C and back; compare group membership and mode. |
| 30–32: confidence, unknowns, limits | الأوامر من دليل macOS 27؛ استمرار المجموعات بعد إعادة التشغيل وأولوية الحافة أمام Dock `UNKNOWN`. / Guide-level evidence; group persistence and edge arbitration unverified. |

## G27-03 — Current experience contracts (partial)

- `g27-03.availability`: Separate Spaces is the documented prerequisite to check when Stage Manager cannot be enabled.
- `g27-03.recent-strip`: Disabling recent-app visibility hides the left-side list; pointer entry can expose the hidden strip.

Independent Linux candidate: Separate stage groups from workspaces and application identities. Maintain recent-strip preference and transient edge reveal separately. Defer arbitration of competing Dock/Stage Manager edge gestures to a single shell owner; no measured Apple priority.

[Cross-component contracts and fixtures](../G27_03_WORKSPACE_CONTRACTS.md). No reference-build measurements; geometry, timings and default preferences remain unverified.
