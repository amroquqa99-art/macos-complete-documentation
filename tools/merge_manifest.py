#!/usr/bin/env python3
"""دمج أجزاء البيان في docs/assets/SOURCES.json."""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PARTS = REPO / "docs" / "assets" / "parts"
OUT = REPO / "docs" / "assets" / "SOURCES.json"

ORDER = {"history": 0, "current": 1, "features": 2, "videos": 3}

merged = {}
for part in sorted(PARTS.glob("*.json")):
    data = json.loads(part.read_text(encoding="utf-8"))
    for a in data.get("assets", []):
        merged[a["file"]] = a

assets = sorted(merged.values(), key=lambda a: (ORDER.get(a["file"].split("/")[0], 9), a["file"]))

manifest = {
    "schema_version": 1,
    "generated_on": "2026-11-28",
    "assets_root": "docs/assets",
    "notes": {
        "wikimedia": "SHA-1 مطابق لقيمة imageinfo API + الأبعاد مطابقة + عنوان الملف مؤكَّد وجوده في نص المقال",
        "apple": "HTTP 200 + نوع المحتوى image/* + أبعاد مقروءة من الملف + مسار الأصل مؤكَّد وجوده في HTML صفحة Apple نفسها + alt text الأصلي لـ Apple",
        "videos": "صورة مصغّرة رسمية لجلسة WWDC + صفحة الجلسة HTTP 200 + عنوان الجلسة مطابق + المدة مُتحقَّق منها من قائمتين مستقلتين في Apple (قائمة الفصول وHLS)",
    },
    "assets": assets,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

groups = {}
for a in assets:
    groups.setdefault(a["file"].split("/")[0], []).append(a)
total_bytes = sum(a.get("bytes", 0) for a in assets)
print(f"wrote {OUT} with {len(assets)} assets")
for g, items in groups.items():
    print(f"  {g:10} {len(items):3} files  {sum(i.get('bytes',0) for i in items)/1024:8.1f} KB")
print(f"  {'TOTAL':10} {len(assets):3} files  {total_bytes/1024/1024:8.2f} MB")
