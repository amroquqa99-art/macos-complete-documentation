"""الترتيب الزمني canonي لأصول التوثيق.

يوفّر قائمة تسلسل الإصدارات من System 1.0 حتى macOS 27 ودالة ترتيب موحّدة
تستخدمها مولّدات المستندات، حتى لا تظهر لقطات التاريخ بترتيب أبجدي غير
منطقي.
"""

from __future__ import annotations

# الترتيب الزمني لإصدارات macOS (الملف المحلي -> اسم الإصدار)
HISTORY_SEQUENCE: list[tuple[str, str]] = [
    ("system-7-6-1.png", "System 7.6.1"),
    ("mac-os-8-1.png", "Mac OS 8.1"),
    ("mac-os-9-0-4.png", "Mac OS 9.0.4"),
    ("mac-os-x-10-0-cheetah.png", "Mac OS X 10.0 Cheetah"),
    ("mac-os-x-10-1-puma.png", "Mac OS X 10.1 Puma"),
    ("mac-os-x-10-2-jaguar.png", "Mac OS X 10.2 Jaguar"),
    ("mac-os-x-10-3-panther.png", "Mac OS X 10.3 Panther"),
    ("mac-os-x-10-4-tiger.png", "Mac OS X 10.4 Tiger"),
    ("mac-os-x-10-5-leopard.png", "Mac OS X 10.5 Leopard"),
    ("mac-os-x-10-6-snow-leopard.png", "Mac OS X 10.6 Snow Leopard"),
    ("mac-os-x-10-7-lion.png", "Mac OS X 10.7 Lion"),
    ("os-x-10-8-mountain-lion.jpg", "OS X 10.8 Mountain Lion"),
    ("os-x-10-9-mavericks.png", "OS X 10.9 Mavericks"),
    ("os-x-10-10-yosemite.png", "OS X 10.10 Yosemite"),
    ("os-x-10-11-el-capitan.png", "OS X 10.11 El Capitan"),
    ("macos-10-12-sierra.png", "macOS 10.12 Sierra"),
    ("macos-10-13-high-sierra.png", "macOS 10.13 High Sierra"),
    ("macos-10-14-mojave.png", "macOS 10.14 Mojave"),
    ("macos-10-15-catalina.png", "macOS 10.15 Catalina"),
    ("macos-11-big-sur.png", "macOS 11 Big Sur"),
    ("macos-12-monterey.png", "macOS 12 Monterey"),
    ("macos-13-ventura.png", "macOS 13 Ventura"),
    ("macos-14-sonoma.png", "macOS 14 Sonoma"),
    ("macos-15-sequoia.png", "macOS 15 Sequoia"),
    ("macos-26-tahoe.png", "macOS 26 Tahoe"),
    ("macos-27-golden-gate.png", "macOS 27 Golden Gate"),
]

HISTORY_LABELS: dict[str, str] = dict(HISTORY_SEQUENCE)
_HISTORY_INDEX: dict[str, int] = {name: i for i, (name, _) in enumerate(HISTORY_SEQUENCE)}


def history_label(filename: str) -> str:
    """اسم الإصدار المقابل لملف لقطة تاريخية."""
    return HISTORY_LABELS.get(filename, filename)


def sort_assets(assets: list[dict]) -> list[dict]:
    """ترتيب الأصول: التاريخ زمنياً، وبقية الأقسام أبجدياً."""
    def key(asset: dict):
        path = asset["file"]
        group = path.split("/")[0]
        if group == "history":
            name = path.split("/")[-1]
            return (0, _HISTORY_INDEX.get(name, 9999), path)
        return (1, 0, path)

    return sorted(assets, key=key)
