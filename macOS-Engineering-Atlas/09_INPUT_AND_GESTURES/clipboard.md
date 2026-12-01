# `input.clipboard` — Clipboard

**السلوك الموثّق / Documented behavior.** الخادم ينقل عناصر متعددة وتمثيلات؛ Pasteboard السحب مخصص لنقل السحب. لا تفترض استمرار التخزين أو مزامنة iCloud من هذا العقد. / Pasteboard supports multiple items and representations, with a drag pasteboard. Persistence and cross-device sync are separate.

**رصد مرجعي / Reference fixture.** انسخ بيانات اختبار نصية وتأكد من اختيار تمثيل مدعوم، ثم اختبر إسقاطًا منفصلًا. / Compare supported and unsupported representations.

**الأدلة / Evidence:** `input.pasteboard-api`. [سجل الأدلة / Registry](../SOURCES.json).

## G27-11 — Search, launcher and actions (partial)

- `g27-11.data-control`: Staging data-control protocol requires privileged access, has per-seat offers invalidated on replacement, and is not listed as supported by Mutter 51 in the inspected third-party support table. Probe actual capability.
- `g27-11.history-search`: Spotlight supports finding previously copied text and files; retention, default enablement and exclusions not established by this excerpt.
- `g27-11.mime-read`: GDK asynchronous clipboard reads negotiate MIME type preferences and support cancellation, without establishing a global clipboard-history privilege.

Independent Linux candidate: History is opt-in, local and bounded; exclude secret/sensitive data by policy, suppress capture while locked, cancel stale MIME reads, allow clear and disable. Never promise detection of every secret. Compositor permission required; do not bypass it.

[Search and actions handoff](../G27_11_SPOTLIGHT_ACTIONS.md). No reference-build measurements or tested host integration.
