"""Conservative offline gallery resolver: no guessed URLs, no downloads.
Input: saved publisher HTML, atlas visual index. Output: candidate JSON.
Usage: python resolve_g27_gallery.py gallery.html g27-visual-links.json > candidates.json
Save the gallery HTML on a network-enabled machine, respecting publisher terms.
Only exact captions/alt text inside a figure (or image alt itself) are accepted.
A candidate is not a verified original, native capture, or calibration.
"""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

PAGE = "https://512pixels.net/projects/aqua-screenshot-library/macos-27-golden-gate/"
MEDIA = re.compile(r"\.(png|jpe?g|webp|avif|gif|tiff?)$", re.I)

def norm(value):
    return " ".join(value.split()).casefold()

def media_url(value):
    if not value:
        return None
    url = urljoin(PAGE, value)
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        return None
    if not MEDIA.search(parsed.path):
        return None
    return url

class Gallery(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.figures = []
        self.frames = []
        self.anchors = []
        self.caption_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "figure":
            self.frames.append({"labels": [], "images": []})
        elif tag == "figcaption" and self.frames:
            self.caption_depth += 1
            self.frames[-1]["labels"].append("")
        elif tag == "a":
            self.anchors.append(media_url(attrs.get("href")))
        elif tag == "img":
            alt = attrs.get("alt", "")
            # The enclosing image link is a possible full-size source.
            # src/lazy src are rendered variants; no transformation of paths.
            image = {"alt": alt, "linked_media": self.anchors[-1] if self.anchors else None,
                     "rendered_media": sorted({u for k in ("src", "data-src", "data-lazy-src")
                                              if (u := media_url(attrs.get(k)))})}
            if self.frames:
                self.frames[-1]["images"].append(image)
            elif alt:
                self.figures.append({"labels": [], "images": [image]})

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag != "img":
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self.frames and self.caption_depth and self.frames[-1]["labels"]:
            self.frames[-1]["labels"][-1] += data

    def handle_endtag(self, tag):
        if tag == "figcaption":
            self.caption_depth = max(0, self.caption_depth - 1)
        elif tag == "figure" and self.frames:
            self.figures.append(self.frames.pop())
        elif tag == "a" and self.anchors:
            self.anchors.pop()

def resolve(html, entries):
    parser = Gallery()
    parser.feed(html)
    results = []
    for entry in entries:
        if entry.get("access") != "GALLERY_LABEL_ONLY":
            continue
        selector = norm(entry["selector"])
        matches = []
        for figure in parser.figures:
            caption_match = selector in {norm(x) for x in figure["labels"]}
            # Captions with multiple images are ambiguous unless exact alt matches.
            for img in figure["images"]:
                alt_match = bool(img["alt"]) and norm(img["alt"]) == selector
                if alt_match or (caption_match and len(figure["images"]) == 1):
                    urls = [img["linked_media"]] if img["linked_media"] else img["rendered_media"]
                    for url in urls:
                        matches.append((url, "ENCLOSING_LINK" if img["linked_media"] else "RENDERED_VARIANT"))
        matches = sorted(set(matches))
        status = "UNRESOLVED" if not matches else "AMBIGUOUS" if len(matches) > 1 else "PUBLISHER_URL_CANDIDATE"
        results.append({"visual_id": entry["id"], "selector": entry["selector"], "parent": PAGE,
                        "status": status, "candidates": [{"url": u, "relation": k} for u,k in matches],
                        "verified": False, "native_dimensions": None, "sha256": None, "calibrated": False})
    return results

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("index", type=Path)
    args = parser.parse_args()
    index = json.loads(args.index.read_text(encoding="utf-8"))
    rows = resolve(args.html.read_text(encoding="utf-8"), index["visuals"])
    print(json.dumps({"schema_version": 1, "parent": PAGE, "results": rows}, indent=2))

if __name__ == "__main__":
    main()
