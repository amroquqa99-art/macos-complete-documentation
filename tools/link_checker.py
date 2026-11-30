"""فحص الروابط الخارجية في التوثيق.

يستخرج كل رابط من ملفات Markdown، ثم يفحصه ليُظهر ما هو:
- **ميت** (404/410 أو خطأ خادم)،
- **محوَّل** إلى مسار مختلف عن المطلوب — وهذا ما يكشف معرّفات WWDC غير
  الموجودة (Apple تعيد تحويلها إلى فهرس WWDC بدل صفحة الجلسة)،
- **سليم**.

يعمل بمكتبة Python القياسية فقط، مع طلبات متوازية وُق�� زمنية لكل طلب.
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
EXCLUDED_DIR_PARTS = {"superpowers"}

USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) macos-docs-link-checker/1.0"

INLINE_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
AUTOLINK_RE = re.compile(r"<https?://[^>\s]+>")
REFERENCE_DEF_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)\s*$", re.MULTILINE)
BARE_URL_RE = re.compile(r"(?<![(\]\w])(https?://[^\s<>\"')\]]+)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
TRAILING_PUNCT = ".,;:!?،؛»«\"'"


def _strip_code_fences(text: str) -> str:
    return CODE_FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def normalize_url(url: str) -> str:
    """تنظيف الرابط من علامات الترقيم الزائدة وعلامات الزاوية."""
    url = url.strip()
    url = url.strip("<>")
    while url and url[-1] in TRAILING_PUNCT:
        url = url[:-1]
    return url


def extract_urls(markdown_text: str) -> list[str]:
    """كل روابط الصور (``![]()``) من Markdown، مع تجاهل أسوار الكود."""
    text = _strip_code_fences(markdown_text)
    urls: list[str] = []
    for match in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)", text):
        urls.append(normalize_url(match.group(1)))
    return [u for u in urls if u]


def extract_links(markdown_text: str) -> list[str]:
    """كل الروابط في Markdown: inline، مرجعية، autolink، وعارضة."""
    text = _strip_code_fences(markdown_text)
    urls: list[str] = []

    for match in INLINE_LINK_RE.finditer(text):
        urls.append(normalize_url(match.group(1)))
    for match in REFERENCE_DEF_RE.finditer(text):
        urls.append(normalize_url(match.group(1)))
    for match in AUTOLINK_RE.finditer(text):
        urls.append(normalize_url(match.group(0)))
    for match in BARE_URL_RE.finditer(text):
        urls.append(normalize_url(match.group(1)))

    seen: set[str] = set()
    unique: list[str] = []
    for url in urls:
        if url and url not in seen:
            seen.add(url)
            unique.append(url)
    return unique


def _same_path(a: str, b: str) -> bool:
    def norm(u: str) -> str:
        path = u.split("?", 1)[0].split("#", 1)[0]
        path = path.rstrip("/").lower()
        return path
    return norm(a) == norm(b)


def classify_status(status: int, final_url: str, requested_url: str) -> str:
    """تصنيف نتيجة الفحص."""
    if status >= 400:
        return "dead"
    if not _same_path(final_url, requested_url):
        return "redirect"
    return "ok"


def check_url(url: str, timeout: int = 25) -> dict:
    """فحص رابط واحد."""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"}, method="GET"
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            final = response.geturl()
            return {
                "status": classify_status(response.status, final, url),
                "code": response.status,
                "final_url": final,
                "detail": "",
            }
    except urllib.error.HTTPError as exc:
        final = exc.geturl() if hasattr(exc, "geturl") else url
        return {
            "status": classify_status(exc.code, final, url),
            "code": exc.code,
            "final_url": final,
            "detail": str(exc.reason) if exc.reason else "",
        }
    except Exception as exc:  # noqa: BLE001 — نريد تصنيف أي خطأ شبكة
        return {
            "status": "error",
            "code": None,
            "final_url": None,
            "detail": f"{type(exc).__name__}: {exc}"[:160],
        }


def check_urls(urls: list[str], timeout: int = 25, workers: int = 8) -> dict:
    """فحص عدّة روابط على التوازي (الروابط الخارجية فقط)."""
    external = [u for u in urls if u.startswith(("http://", "https://"))]
    if not external:
        return {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda u: check_url(u, timeout), external))
    return dict(zip(external, results))


def scan_markdown(docs_dir: Path = DOCS_DIR) -> dict:
    """مسح كل ملفات Markdown وجمع الروابط."""
    docs_dir = Path(docs_dir)
    files: dict[str, list[str]] = {}
    all_urls: list[str] = []
    for md in sorted(docs_dir.rglob("*.md")):
        rel = md.relative_to(docs_dir)
        if EXCLUDED_DIR_PARTS & set(rel.parts):
            continue
        urls = extract_links(md.read_text(encoding="utf-8"))
        files[str(rel)] = urls
        all_urls.extend(urls)
    unique = list(dict.fromkeys(all_urls))
    return {"files": files, "urls": unique, "results": check_urls(unique)}


def render_report(scan: dict) -> str:
    """تقرير عربي قابل للقراءة."""
    results = scan.get("results", {})
    lines: list[str] = []
    lines.append("=== فحص الروابط الخارجية ===")
    lines.append("")

    counts = {"ok": 0, "redirect": 0, "dead": 0, "error": 0}
    for res in results.values():
        counts[res.get("status", "error")] = counts.get(res.get("status", "error"), 0) + 1

    problems = {u: r for u, r in results.items() if r.get("status") != "ok"}
    if not problems:
        lines.append(f"كل الروابط ({len(results)}) سليمة — لا يوجد رابط ميت ولا تحويل غير متوقّع.")
        return "\n".join(lines)

    by_file: dict[str, list[str]] = {}
    for fname, urls in scan.get("files", {}).items():
        for url in urls:
            if url in problems:
                by_file.setdefault(fname, []).append(url)
    for fname in sorted(by_file):
        lines.append(f"--- {fname}")
        for url in by_file[fname]:
            res = problems[url]
            code = res.get("code")
            detail = res.get("detail") or ""
            final = res.get("final_url") or ""
            extra = f" -> {final}" if final and final != url else ""
            suffix = f" ({detail})" if detail else ""
            lines.append(f"    [{res['status']}] {url}{extra}{suffix}")
        lines.append("")

    lines.append(
        f"المجموع: {len(results)} رابط — "
        f"سليم: {counts.get('ok', 0)}، "
        f"تحويل: {counts.get('redirect', 0)}، "
        f"ميت: {counts.get('dead', 0)}، "
        f"خطأ: {counts.get('error', 0)}"
    )
    return "\n".join(lines)


def main() -> int:
    scan = scan_markdown(DOCS_DIR)
    print(render_report(scan))
    results = scan.get("results", {})
    bad = [u for u, r in results.items() if r.get("status") == "dead"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
