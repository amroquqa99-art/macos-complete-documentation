# هيكل المستودع (GitHub Repository Structure)

> دليل تنظيم الملفات في مستودع macOS Complete Documentation على GitHub.

## 1. الهيكل العام

```
macos-complete-documentation/
├── README.md                      # هذا الملف الرئيسي
├── docs/
│   ├── specs/
│   │   └── 2026-11-28-macos-27-golden-gate-design-doc.md
│   ├── history/
│   │   └── macos-version-timeline.md
│   ├── current-version/
│   │   └── macos-27-golden-gate.md
│   ├── features/
│   │   ├── apple-intelligence.md
│   │   ├── siri-ai.md
│   │   └── visual-intelligence.md
│   ├── ui-design/
│   │   ├── liquid-glass.md
│   │   ├── icons-typography.md
│   │   └── motion-accessibility.md
│   ├── upgrades-maintenance/
│   │   ├── compatibility.md
│   │   ├── update-channels.md
│   │   └── security-updates.md
│   └── github-publish/
│       ├── repo-structure.md
│       ├── ci-cd-workflows.md
│       └── contribution-guide.md
└── github-publish/                 # (مجلد منفصل للـ CI/CD)
    ├── .github/
    │   └── workflows/
    └── CONTRIBUTING.md
```

## 2. ملفات الـ Docs الرئيسية

| المجلد | الملف | الوصف |
|---|---|---|
| `docs/specs/` | `2026-11-28-macos-27-golden-gate-design-doc.md` | وثيقة التصميم المعتمدة (per brainstorming) |
| `docs/history/` | `macos-version-timeline.md` | الجدول الزمني للإصدارات |
| `docs/current-version/` | `macos-27-golden-gate.md` | تفاصيل الإصدار الحالي |
| `docs/features/` | apple-intelligence.md، siri-ai.md، visual-intelligence.md | ميزات Apple Intelligence / Siri AI / Visual Intelligence |
| `docs/ui-design/` | liquid-glass.md، icons-typography.md، motion-accessibility.md | تصميم UI: Liquid Glass، الأيقونات، الحركة |
| `docs/upgrades-maintenance/` | compatibility.md، update-channels.md، security-updates.md | التوافق، قنوات التحديث، الأمان |
| `docs/github-publish/` | repo-structure.md، ci-cd-workflows.md، contribution-guide.md | نشر على GitHub |

## 3. ملف الـ Workflows (CI/CD)

### `.github/workflows/changelog.yml`

```yaml
name: Generate Changelog

on:
  schedule:
    - cron: '0 9 * * 1'   # كل يوم الاثنين الساعة 09:00 UTC
  workflow_dispatch:

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Fetch latest version from git tags
        run: git tag --sort=-version:refname | grep 'v*' > versions.txt
      - name: Create CHANGELOG entry
        run: |
          echo "## [Unreleased]" >> CHANGELOG.md
          cat versions.txt >> CHANGELOG.md
```

*(سيتم تفصيله في `ci-cd-workflows.md`)*

## 4. تراخيص

- النصوص: **MIT License** — راجع `LICENSE`.
- الصور والروابط: ملكية شركة Apple Inc. (لا يتم تعديلها).

---

## 🔗 مراجع

- دليل المساهمات: https://github.com/<your-user>/macos-complete-documentation/blob/main/CONTRIBUTING.md

---

*آخر تحديث: 28 نوفمبر 2026*