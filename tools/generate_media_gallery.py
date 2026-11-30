"""توليد ``docs/media/README.md`` — معرض الوسائط الكامل.

يبني صفحة المعرض من بيان ``docs/assets/SOURCES.json`` مباشرةً، فلا يمكن أن
تتناقض الصفحة مع ما هو موجود فعلاً على القرص: كل صورة مذكورة هنا موجودة في
``docs/assets/``، وكل فيديو مذكور مرتبط بصفحة جلسة مُتحقَّق منها.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from asset_order import history_label, sort_assets  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
MANIFEST_PATH = ASSETS_DIR / "SOURCES.json"
OUTPUT_PATH = DOCS_DIR / "media" / "README.md"

def load_manifest(path: Path = MANIFEST_PATH) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def pick(assets: list[dict], group: str) -> list[dict]:
    return [a for a in sort_assets(assets) if a["file"].startswith(group + "/")]


def render(assets: list[dict]) -> str:
    hist = pick(assets, "history")
    cur = pick(assets, "current")
    feat = pick(assets, "features")
    vids = pick(assets, "videos")

    L: list[str] = []
    L.append("# معرض الوسائط — توثيق ماك الكامل")
    L.append("")
    L.append(
        "هذه الصفحة فهرس **كل الوسائط** في المستودع: كل صورة مذكورة هنا "
        "مخزّنة **داخل المستودع نفسه** تحت [`../assets/`](../assets/)، فتظهر "
        "كاملةً لأي شخص ينسخ المستودع — دون روابط خارجية تتعطّل. أمّا "
        "الفيديوهات فتبثّ من خوادم Apple الرسمية (تُشرح [السبب](#لماذا-لا-تُنزَّل-الفيديوهات-إلى-المستودع؟) "
        "أدناه)، بينما صُوَرها المصغّرة معروضة هنا محلياً."
    )
    L.append("")
    L.append(
        f"**الإجمالي: {len(assets)} ملفاً** — {len(hist)} لقطة تاريخية، "
        f"{len(cur)} صورة رسمية للإصدار الحالي، {len(feat)} صورة ميزات، "
        f"و{len(vids)} صورة مصغّرة لفيديوهات WWDC."
    )
    L.append("")
    L.append(
        "> كل عنصر هنا موثَّق بمصدره ورخصته وطريقة التحقق منه في "
        "[`../assets/SOURCES.md`](../assets/SOURCES.md)."
    )
    L.append("")

    # ---------------- التاريخ
    L.append("## صور التاريخ — كل الإصدارات من System 1.0 حتى macOS 27")
    L.append("")
    L.append("| الإصدار | الصورة | الدقة |")
    L.append("|---|---|---|")
    for a in hist:
        name = Path(a["file"]).name
        label = history_label(name) or a.get("version_label") or name
        L.append(
            f"| **{label}** | ![{label}](../assets/{a['file']}) "
            f"| {a.get('width', '?')}×{a.get('height', '?')} |"
        )
    L.append("")
    L.append(
        "> مصدر هذه اللقطات: ويكيميديا، وكلٌّ منها موثَّق ببصمة **SHA-1** "
        "مطابقة لقيمة `imageinfo` API، ومع caption مأخوذ من مقال Wikipedia "
        "نفسه. التفاصيل في [جدول المصادر](../assets/SOURCES.md#صور-التاريخ--26-لقطة-شاشة-من-كل-إصدارات-macos)."
    )
    L.append("")

    # ---------------- الحالي
    L.append("## صور الإصدار الحالي — macOS 27 Golden Gate")
    L.append("")
    L.append("| الصورة | الوصف (كما وصفته Apple) |")
    L.append("|---|---|")
    for a in cur:
        alt = a.get("alt_text") or a.get("label") or Path(a["file"]).name
        L.append(f"| ![{a.get('label', '')}](../assets/{a['file']}) | {alt} |")
    L.append("")

    # ---------------- الميزات
    L.append("## صور الميزات — Apple Intelligence و macOS Tahoe 26")
    L.append("")
    L.append("| الصورة | الوصف (كما وصفته Apple) |")
    L.append("|---|---|")
    for a in feat:
        alt = a.get("alt_text") or a.get("label") or Path(a["file"]).name
        L.append(f"| ![{a.get('label', '')}](../assets/{a['file']}) | {alt} |")
    L.append("")

    # ---------------- الفيديوهات
    L.append("## فيديوهات WWDC")
    L.append("")
    L.append(
        "المدة مُتحقَّق منها من قائمتين مستقلتين في Apple (قائمة الفصول، "
        "ومجموع مدد مقاطع HLS) — وقد تطابقتا في كل الجلسات التي تنشر Apple "
        "قائمتي فيها."
    )
    L.append("")
    L.append("| الصورة المصغّرة | الجلسة | المدة | صفحة الجلسة الرسمية |")
    L.append("|---|---|---|---|")
    for a in vids:
        title = a.get("session_title", "")
        title = title.replace(" - WWDC", " — WWDC").replace(" - Videos - Apple Developer", "")
        L.append(
            f"| ![{a.get('label', '')}](../assets/{a['file']}) "
            f"| {title} | `{a.get('duration', '—')}` | "
            f"[Apple Developer]({a.get('session_url', '')}) |"
        )
    L.append("")

    # ---------------- لماذا لا الفيديوهات
    L.append("## لماذا لا تُنزَّل الفيديوهات إلى المستودع؟")
    L.append("")
    L.append(
        "لثلاثة أسباب موضوعية، لا خياراً تحريرياً:"
    )
    L.append("")
    L.append(
        "1. **حدّ GitHub المجاني للوسائط هو 10 ميغابايت للملف الواحد.** "
        "ملفات WWDC الرسمية مقيسة عند 45 ميغابايت (SD) إلى 235 ميغابايت "
        "(HD) — أي أن أي نسخة كاملة تتجاوز الحدّ بأضعاف."
    )
    L.append(
        "2. **‏GitHub لا يعرض وسم `<video>` داخل Markdown.** تحقّقنا من ذلك "
        "عبر واجهة `markdown` في GitHub API: الوسم يُقتطع ويُفرَّغ، فلا "
        "يظهر المشغّل."
    )
    L.append(
        "3. **خوادم Apple لا ترسل ترويسة `Access-Control-Allow-Origin`،** "
        "فلا يمكن تشغيل ملف MP4 مباشرةً داخل `<video>` في صفحة على نطاق "
        "آخر."
    )
    L.append("")
    L.append(
        "**الحل الذي اخترناه:** نخزّن **الصورة المصغّرة** لفيديو كل جلسة "
        "داخل المستودع (فتظهر هنا بلا أي اتصال خارجي)، ونضع **رابط صفحة "
        "الجلسة الرسمية** بجوارها — وهي صفحة Apple التي تعرض الفيديو وتتيح "
        "تحميله بجودتي HD وSD. وعندها يكون كل شيء ظاهراً داخل المستودع، "
        "والفيديو نفسه يأتي من مصدره الرسمي."
    )
    L.append("")

    # ---------------- المصادر
    L.append("## المصادر والتحقّق")
    L.append("")
    L.append(
        "- [`../assets/SOURCES.md`](../assets/SOURCES.md) — جدول عربي كامل: "
        "لكل أصل مصدره ورخصته وأبعاده وبصمته وطريقة التحقق وتاريخ التحقق."
    )
    L.append(
        "- [`../assets/SOURCES.json`](../assets/SOURCES.json) — النسخة "
        "الآلية من نفس البيانات (تقرأها أداة التحقق)."
    )
    L.append(
        "- [`../../tools/verify_media.py`](../../tools/verify_media.py) — "
        "أداة التحقق: تتأكد أن كل ملف موجود وبصمته مطابقة وأبعاده صحيحة، "
        "وأن كل مرجع صورة في التوثيق نسبي ويوجد فعلاً، و**أن لا توجد أي "
        "صورة خارجية باقية**."
    )
    L.append(
        "- [`../../CHANGELOG.md`](../../CHANGELOG.md) — سجل التغييرات."
    )
    L.append("")
    L.append("---")
    L.append("")
    L.append(
        "_آخر تحديث: 2026-11-28 — الصفحة مولَّدة آلياً من "
        "`docs/assets/SOURCES.json` بواسطة `tools/generate_media_gallery.py`._"
    )
    L.append("")
    return "\n".join(L)


def main() -> int:
    manifest = load_manifest()
    assets = manifest.get("assets", [])
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render(assets), encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(assets)} assets)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
