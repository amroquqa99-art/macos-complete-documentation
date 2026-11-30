# سير عمل CI/CD (GitHub Actions)

> سير عمل أتمتة نشر التوثيق وتحديث السجل (Changelog)، وفحص الروابط، ونشر Pages.

## 1. العمل اليومي (Daily Schedule)

- **الجدول**: كل يوم الاثنين الساعة 09:00 UTC.
- **الهدف**: فحص الروابط الداخلية، إضافة إصدارات جديدة تلقائياً، تحديث `CHANGELOG.md`.

## 2. المهام

| الخطوة | الوصف | الأداة |
|---|---|---|
| 1 | تشغيل Action لجمع الإصدارات من Git Tags | `actions/checkout`, `git tag` |
| 2 | إنشاء ملف `versions.txt` (الإصدارات مرتبة حسب الإصدار) | shell |
| 3 | كتابة قسم `[Unreleased]` في `CHANGELOG.md` | `echo >> CHANGELOG.md` |
| 4 | التحقق من وجود روابط داخلية (internal links) | script check-links.sh |
| 5 | نشر `docs/` على GitHub Pages | `gh-pages` أو `mkdocs serve` |

## 3. مثال على Action (YAML)

```yaml
name: Daily Changelog Update

on:
  schedule:
    - cron: '0 9 * * 1'
  workflow_dispatch:

jobs:
  update-changelog:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Generate changelog entries
        run: |
          git tag --sort=-version:refname | grep 'v*' > versions.txt
          echo "## [Unreleased]" >> CHANGELOG.md
          while read -r line; do
            echo "- $line" >> CHANGELOG.md
          done < versions.txt
      - name: Commit and push changes
        run: |
          git config user.name "Automated Changelog Bot"
          git config user.email "automation@macos-docs.opencode"
          git add docs/ CHANGELOG.md
          git commit -m "chore: update changelog for $(date +%Y-%m-%d)"
          git push
```

## 4. فحص الروابط (Link Check)

```bash
#!/bin/bash
# scripts/check-links.sh
for file in docs/*.md;
do
  if grep -q 'https://www.apple.com/os/macos/' "$file"; then
    echo "✓ $file contains valid Apple link"
  else
    echo "⚠ $file missing Apple link"
  fi
done
```

## 5. نشر Pages

- إذا اخترنا **MkDocs/Docusaurus**: `mkdocs serve -p 8000`
- إذا اخترنا **GitHub Pages**: `git push origin main && gh pages deploy`

---

## 🔗 مراجع

- Apple security releases: https://support.apple.com/en-us/100100
- GitHub Actions Docs: https://docs.github.com/en/actions

---

*آخر تحديث: 28 نوفمبر 2026*
