"""تحقّق من وسائط التوثيق.

الأداة تتحقق من ثلاثة أشياء:
1. كل أصل مُسجَّل في ``docs/assets/SOURCES.json`` موجود فعلاً، وبصمته (SHA-256
   و/أو SHA-1) مطابقة، وأبعاده مطابقة لِما سُجِّل.
2. كل مرجع صورة داخل Markdown نسبي ويشير إلى ملف موجود على القرص.
3. لا توجد أي صورة خارجية (hotlinked) باقية داخل التوثيق — كل الصور تُخزَّن
   داخل المستودع نفسه.

تُستخدم المكتبة القياسية في Python فقط، مع ``identify`` من ImageMagick لقراءة
أبعاد الصور.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
MANIFEST_PATH = ASSETS_DIR / "SOURCES.json"

# أي مجلد يُستثنى من فحص مراجع Markdown (ملاحظات داخلية غير منشورة)
EXCLUDED_DIR_PARTS = {"superpowers"}

MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
REMOTE_RE = re.compile(r"^https?://", re.IGNORECASE)


def _digest(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    """SHA-256 لملف."""
    return _digest(Path(path), "sha256")


def sha1_file(path: Path) -> str:
    """SHA-1 لملف (مطابقة لبصمة ويكيميديا)."""
    return _digest(Path(path), "sha1")


def image_dimensions(path: Path):
    """أبعاد الصورة عبر ``identify``، أو ``None`` إذا لم تكن صورة صالحة."""
    try:
        out = subprocess.run(
            ["identify", "-format", "%w %h", str(path)],
            capture_output=True, text=True, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if out.returncode != 0:
        return None
    parts = out.stdout.split()
    if len(parts) < 2:
        return None
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        return None


def load_manifest(path: Path = MANIFEST_PATH) -> dict:
    """تحميل بيان المصادر."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _iter_markdown(docs_dir: Path):
    for md in Path(docs_dir).rglob("*.md"):
        rel = md.relative_to(docs_dir)
        if EXCLUDED_DIR_PARTS & set(rel.parts):
            continue
        yield md


def check_manifest_files(manifest: dict, assets_dir: Path) -> list[str]:
    """فحص وجود الملفات ومطابقة البصمات والأبعاد."""
    errors: list[str] = []
    assets_dir = Path(assets_dir)
    for asset in manifest.get("assets", []):
        rel = asset.get("file", "")
        if not rel:
            errors.append("manifest entry without 'file'")
            continue
        path = assets_dir / rel
        if not path.exists():
            errors.append(f"missing file: {rel}")
            continue
        if "sha256" in asset and sha256_file(path) != asset["sha256"]:
            errors.append(f"sha256 mismatch: {rel}")
        if "sha1" in asset and sha1_file(path) != asset["sha1"]:
            errors.append(f"sha1 mismatch: {rel}")
        if "width" in asset and "height" in asset:
            dims = image_dimensions(path)
            if dims is None:
                errors.append(f"not a valid image: {rel}")
            elif dims != (asset["width"], asset["height"]):
                errors.append(
                    f"dimension mismatch: {rel} expected "
                    f"{asset['width']}x{asset['height']} got {dims[0]}x{dims[1]}"
                )
    return errors


def check_markdown_refs(docs_dir: Path = DOCS_DIR) -> list[str]:
    """كل مرجع صورة نسبي يجب أن يشير إلى ملف موجود."""
    errors: list[str] = []
    docs_dir = Path(docs_dir)
    for md in _iter_markdown(docs_dir):
        text = md.read_text(encoding="utf-8")
        for ref in MD_IMAGE_RE.findall(text):
            ref = ref.split("#")[0].strip()
            if not ref or REMOTE_RE.match(ref):
                continue
            target = (md.parent / ref).resolve()
            if not target.exists():
                errors.append(f"{md.relative_to(docs_dir)} -> missing ref: {ref}")
    return errors


def check_external_image_refs(docs_dir: Path = DOCS_DIR) -> list[str]:
    """لا يجوز بقاء أي صورة خارجية داخل التوثيق."""
    errors: list[str] = []
    docs_dir = Path(docs_dir)
    for md in _iter_markdown(docs_dir):
        text = md.read_text(encoding="utf-8")
        for ref in MD_IMAGE_RE.findall(text):
            ref = ref.strip()
            if REMOTE_RE.match(ref):
                errors.append(f"{md.relative_to(docs_dir)} -> external image ref: {ref}")
    return errors


def main() -> int:
    if not MANIFEST_PATH.exists():
        print(f"ERROR: manifest missing: {MANIFEST_PATH}", file=sys.stderr)
        return 2
    try:
        manifest = load_manifest()
    except json.JSONDecodeError as exc:
        print(f"ERROR: manifest is not valid JSON: {exc}", file=sys.stderr)
        return 2

    errors = check_manifest_files(manifest, ASSETS_DIR)
    errors += check_markdown_refs(DOCS_DIR)
    errors += check_external_image_refs(DOCS_DIR)

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for err in errors:
            print("  -", err)
        return 1

    count = len(manifest.get("assets", []))
    print(f"OK: {count} assets verified, all refs local and valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
