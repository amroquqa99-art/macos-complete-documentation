# macOS Complete Engineering Atlas

مرجع هندسي ثنائي اللغة قيد البناء. ابدأ من [الفهرس](MASTER_INDEX.md)، ثم [النظام المرجعي](02_REFERENCE_SYSTEM.md) و[مصفوفة القبول](ACCEPTANCE_MATRIX.md). يفرق الفهرس بين ما اكتُشف وما له مواصفة أولية، وتفصل التقارير بين اختبارات البيانات واختبارات التطابق مع macOS.

A bilingual engineering reference in progress. Start with the [index](MASTER_INDEX.md), [reference system](02_REFERENCE_SYSTEM.md), and [acceptance matrix](ACCEPTANCE_MATRIX.md). The catalog distinguishes discovered components from initial specifications. Reports distinguish data checks from macOS fidelity tests.

[المهام المتبقية / Remaining tasks](TASKS.md)

```sh
python3 -B -m unittest discover -s macOS-Engineering-Atlas/25_TEST_SCENARIOS -v
```

**أولوية التنفيذ الحالية / Current execution priority:** [Golden Gate 27 experience parity](G27_EXPERIENCE_PLAN.md) · [component queue](G27_EXPERIENCE_QUEUE.csv). Complete current experience and Linux implementation evidence before expanding history. Existing acceptance gates remain in force.

[Security/privacy atlas G27-24](G27_24_SECURITY_AND_PRIVACY.md) — stable 27.2.1 versus 27.3 beta-only permission changes are version-scoped; all native fixtures remain open.
