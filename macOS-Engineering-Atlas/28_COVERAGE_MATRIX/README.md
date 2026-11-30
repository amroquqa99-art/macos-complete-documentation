# مصفوفة التغطية والعلاقات / Coverage and relations

## components.csv — الحالة الرسمية / authoritative state

كل صف مكوّن مرشح، فئتة (بقيمة `discovered` قبل وجود سجل أو `specified` بعده) ومسار سجله. المعرّفات فريدة ولا تتغيّر بعد إضافتها. / One row per candidate component: its section, `discovered` before a record exists and `specified` after, plus its record path. IDs are unique and stable once assigned.

## relations.csv — علاقات مشتقّة من الأدلة / evidence-derived relations

كل صف يعني أن سجل المكوّن يستشهد بمطالبة مكتوبة في عائلته أو في عائلة أخرى. هذا اشتقاق آلي من معرّفات الأدلة الواردة بين علامات التنصيص الخلفية في نص السجل (سواءً في قسم الأدلّة أو صف القالب)، وليس رأيًا هندسيًا. / Each row states that a record cites a claim written in its own or another family. The file is derived mechanically from the claim identifiers quoted in a record's text, whether in its evidence section or another template field, not from an engineering opinion.

| Column / العمود | المعنى / Meaning |
|---|---|
| `source_component` | مكوّن يستشهد بالمطالبة / Component that cites the claim |
| `target_claim` | معرّف المطالبة في [SOURCES.json](../SOURCES.json) / Claim ID in the evidence registry |
| `target_family` | عائلة المكوّن من بادئة المعرّف / Claim's component family prefix |

الحافة تشير إلى اعتمادية سجل على دليل، وليس إلى تبعية زمنية أو بنيوية بين مكوّنين. لا تستنتج منها أن تعديل أحد طرفين يستلزم تعديل الآخر. / An edge marks record dependence on a claim, not a causal or structural dependency between components. Changing one side does not require changing the other.

يُعاد التحقق من الملف عبر [اختبار العقد](../25_TEST_SCENARIOS/test_atlas.py) الذي يعيد الاشتقاق من السجلات. / The file is validated by a contract test that re-derives it from the records.