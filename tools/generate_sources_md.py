"""توليد ``docs/assets/SOURCES.md`` من بيان ``docs/assets/SOURCES.json``.

يقبل هذا الأداة مصدرين للبيان: الملف المدمج ``SOURCES.json`` أو مجلد أجزاء
``docs/assets/parts/`` (عند وجوده يُدمج تلقائياً). المخرجات وثيقة عربية
توثّق أصل كل صورة ورخصتها وطريقة التحقق منها.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from asset_order import sort_assets  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
PARTS_DIR = ASSETS_DIR / "parts"
MANIFEST_PATH = ASSETS_DIR / "SOURCES.json"
OUTPUT_PATH = ASSETS_DIR / "SOURCES.md"

GROUP_ORDER = ["history", "current", "features", "videos"]
GROUP_TITLES = {
    "history": "صور التاريخ — 26 لقطة شاشة من كل إصدارات macOS",
    "current": "صور الإصدار الحالي — macOS 27 Golden Gate (صور Apple الرسمية)",
    "features": "صور الميزات — Apple Intelligence و macOS Tahoe 26 (صور Apple الرسمية)",
    "videos": "الصور المصغّرة لفيديوهات WWDC (Apple Developer)",
}


def load_manifest(path: Path = MANIFEST_PATH) -> dict:
    """تحميل بيان المصادر."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def merge_fragments(parts_dir: Path = PARTS_DIR) -> dict:
    """دمج أجزاء البيان في ``parts/`` مع حذف التكرار (آخر نسخة تفوز)."""
    merged: dict[str, dict] = {}
    for part in sorted(Path(parts_dir).glob("*.json")):
        data = json.loads(part.read_text(encoding="utf-8"))
        for asset in data.get("assets", []):
            merged[asset["file"]] = asset
    return {"assets": list(merged.values())}


def group_assets(assets: list[dict]) -> dict[str, list[dict]]:
    """تجميع الأصول حسب المجلد، بترتيب ثابت."""
    groups: dict[str, list[dict]] = {}
    for asset in sort_assets(assets):
        groups.setdefault(asset["file"].split("/")[0], []).append(asset)
    ordered: dict[str, list[dict]] = {}
    for name in GROUP_ORDER:
        if name in groups:
            ordered[name] = groups.pop(name)
    for name in sorted(groups):
        ordered[name] = groups[name]
    return ordered


def format_bytes(n: int) -> str:
    """حجم بصيغة سهلة القراءة."""
    if not n:
        return "—"
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / (1024 * 1024):.1f} MB"


def _escape(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def asset_row(asset: dict, index: int) -> str:
    """صف واحد في جدول Markdown."""
    rel = asset.get("file", "")
    what = asset.get("version_label") or asset.get("label") or Path(rel).name
    source_page = asset.get("source_page") or ""
    source_url = asset.get("source_url") or asset.get("poster_source_url") or ""
    if source_page:
        source = f"[صفحة المصدر]({source_page})"
    elif source_url:
        source = f"[الملف الأصلي]({source_url})"
    else:
        source = "—"
    license_ = asset.get("license") or "—"
    width, height = asset.get("width"), asset.get("height")
    dims = f"{width}×{height}" if width and height else "—"
    size = format_bytes(asset.get("bytes", 0))
    digest = asset.get("sha256") or asset.get("sha1")
    digest = f"`{digest[:12]}…`" if digest else "—"
    verification = _escape(asset.get("verification", "—"))
    date = asset.get("verified_on", "—")
    return (
        f"| {index} | `{rel}` | {_escape(what)} | {source} | {_escape(license_)} "
        f"| {dims} | {size} | {digest} | {verification} | {date} |"
    )


HEADER = (
    "| # | الملف المحلي | ما تُظهره | المصدر | الرخصة | الأبعاد | الحجم "
    "| SHA-256 | طريقة التحقق | تاريخ التحقق |"
)
SEPARATOR = "|---|---|---|---|---|---|---|---|---|---|"

INTRO = """كل صورة معروضة في هذا التوثيق **مخزّنة داخل المستودع نفسه** تحت
`docs/assets/`. هذا يعني أن أي شخص ينسخ المستودع (clone أو fork) يرى الصور
تظهر كاملةً دون أي اعتماد على روابط خارجية، ودون أن يتعطّل العرض إن غيّرت
Apple أو Wikimedia روابطها.

هذه الوثيقة تسرد لكل أصل: **من أين جاء**، و**ما هي رخصته**، و**كيف تحقّقنا
من أنه مطابق تماماً للمصدر**، و**متى تحقّقنا**. النسخة الآلية من نفس البيانات
موجودة في [`SOURCES.json`](SOURCES.json)، ويُتحقّق منها آلياً في كل push عبر
[`tools/verify_media.py`](../../tools/verify_media.py).

> **قاعدة التوثيق:** لا يُقبل أي عنصر بلا مصدر قابل للتحقق. صورة بلا مصدر
> = خطأ، لا زخرفة."""


def render_document(assets: list[dict], generated_on: str) -> str:
    """بناء وثيقة المصادر كاملةً."""
    groups = group_assets(assets)
    lines: list[str] = []
    lines.append("# مصادر الوسائط والتحقق منها")
    lines.append("")
    lines.append(INTRO)
    lines.append("")
    lines.append("## كيف نتحقّق من صحّة الصور؟")
    lines.append("")
    lines.append(
        "نعتمد ثلاث فئات من الأدلة، لكل منها طريقة مختلفة لأن المصادر نفسها "
        "توفّر كميات مختلفة من الضمانات:"
    )
    lines.append("")
    lines.append(
        "### 1) صور Wikimedia — بصمة SHA-1 من الـ API"
    )
    lines.append("")
    lines.append(
        "واجهة `imageinfo` في ويكيميديا تنشر بصمة **SHA-1** لكل ملف مخزَّن "
        "لديها. لذلك: نزّلنا الملف بأنفسنا، ثم حسبنا بصمة SHA-1 محلياً على "
        "البايتات المنزَّلة، وقارنّاها بالقيمة المنشورة. **التطابق يعني أن "
        "الملف مطابق بايت-ببايت للملف الذي يستضيفه ويكيميديا نفسه** — وهو "
        "أقوى دليل متاح علناً. ثم أكّدنا وجود عنوان الملف في نص "
        "مقال Wikipedia المعني، وسجّلنا caption الذي كتبه Wikipedia، حتى لا "
        "تنسب صورة إلى إصدار لا يطابقها."
    )
    lines.append("")
    lines.append(
        "### 2) صور Apple — الدليل المُركَّب"
    )
    lines.append("")
    lines.append(
        "Apple لا تنشر بصمات للملفات. لذلك نبني الدليل من أربع قطع مستقلة: "
        "(أ) استجابة **HTTP 200** مع نوع المحتوى `image/*`، (ب) **أبعاد حقيقية** "
        "مقروءة من الملف عبر `identify` — وهو ما يكشف أي صفحة HTML مخبّأة "
        "بدل صورة، (ج) **تأكيد أن مسار الأصل مضمَّن في HTML صفحة Apple نفسها** "
        "التي تنشرها، (د) **نص `alt` الأصلي من Apple** وهو وصفٌ رسمته Apple "
        "للصورة نفسها — فنستعمله التعريف الرسمي لما تظهره الصورة."
    )
    lines.append("")
    lines.append(
        "### 3) الصور المصغّرة لفيديوهات WWDC"
    )
    lines.append("")
    lines.append(
        "نفس دليل صور Apple، مع إضافة تأكيد أن **صفحة الجلسة نفسها** تعيد "
        "HTTP 200 وأن **عنوان الجلسة في الصفحة يطابق** ما نوثّقناه. المدة "
        "مُتحقَّق منها من قائمتين مستقلتين في Apple: قائمة الفصول "
        "(`data-chapter-end-time`) وحساب مجموع مدد مقاطع HLS/CMAF — وقد "
        "تطابقت القائمتان في كل الجلسات التي تنشر Apple لقائمتي فيها."
    )
    lines.append("")
    lines.append("## ملخّص الأرقام")
    lines.append("")
    lines.append("| القسم | عدد الملفات | إجمالي الحجم |")
    lines.append("|---|---|---|")
    for name, items in groups.items():
        total = sum(i.get("bytes", 0) for i in items)
        lines.append(f"| {name} | {len(items)} | {format_bytes(total)} |")
    total_all = sum(a.get("bytes", 0) for a in assets)
    lines.append(f"| **الإجمالي** | **{len(assets)}** | **{format_bytes(total_all)}** |")
    lines.append("")

    for name, items in groups.items():
        title = GROUP_TITLES.get(name, f"قسم {name}")
        lines.append(f"## {title}")
        lines.append("")
        if name == "history":
            lines.append(
                "> **ملاحظة أمانة علمية:** ملف `mac-os-9-0-4.png` يحمل في "
                "اسمه `9.0.4`، لكن caption الذي نشرته Wikipedia على مقال "
                "Mac OS 9 يصفه بأنه «Screenshot of Mac OS 9.2.2». الصورة "
                "تُظهر واجهة Mac OS 9.x بشكل قاطع، لكن **نقطة الإصدار "
                "الدقيقة غير قابلة للإثبات من مصادرنا** — لذلك نوثّق "
                "الاسمين كما هما في ويكيميديا دون تفضيل أحدهما على الآخر."
            )
            lines.append("")
        lines.append(HEADER)
        lines.append(SEPARATOR)
        for i, asset in enumerate(items, 1):
            lines.append(asset_row(asset, i))
        lines.append("")

    lines.append("## رخص الصور")
    lines.append("")
    lines.append(
        "- **صور Apple**: جميعها تبقى © Apple Inc.، وتُستخدم هنا لأغراض "
        "توثيقية وتعليمية مع نسبة العمل إلى Apple ورابط مباشر إلى الصفحة "
        "الأصلية لكل صورة في الجدول أعلاه. أي طالب إزالة يمكنه الرجوع إلى "
        "صفحة المصدر مباشرة."
    )
    lines.append(
        "- **صور Wikipedia**: رُفعت إلى Wikipedia الإنجليزية كملفات "
        "«استخدام عادل» (Fair use) غير حرة، وهي كذلك يوثّقها ويكيميديا نفسها "
        "في صفحة كل ملف (`LicenseShortName`). رابط صفحة الملف مذكور في "
        "الجدول أعلاه لكل صورة على حدة."
    )
    lines.append(
        "- **نصوص التوثيق**: رخصة MIT (انظر [`LICENSE`](../../LICENSE))."
    )
    lines.append("")
    lines.append(f" آخر تحديث: {generated_on}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    if PARTS_DIR.exists() and any(PARTS_DIR.glob("*.json")):
        manifest = merge_fragments(PARTS_DIR)
    else:
        manifest = load_manifest(MANIFEST_PATH)
    assets = manifest.get("assets", [])
    generated_on = manifest.get("generated_on", "2026-11-28")
    OUTPUT_PATH.write_text(render_document(assets, generated_on), encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(assets)} assets)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
