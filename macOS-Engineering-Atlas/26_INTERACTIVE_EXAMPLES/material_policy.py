"""Independent policy; no Apple renderer or measured defaults."""
from dataclasses import dataclass


@dataclass(frozen=True)
class MaterialRequest:
    role: str
    backdrop: str
    external_sampling: bool = False
    bright_media: bool = False
    existing_dimming: bool = False
    reduce_transparency: bool = False
    increase_contrast: bool = False
    reduce_motion: bool = False


def choose(request):
    if request.role not in {"content", "navigation", "media-control"}:
        raise ValueError("unknown role")
    if request.backdrop not in {"within-window", "behind-window"}:
        raise ValueError("unknown backdrop")
    opaque = (request.reduce_transparency or
              (request.backdrop == "behind-window" and not request.external_sampling))
    if opaque:
        material = "opaque-fallback"
    elif request.role == "content":
        material = "standard"
    elif request.role == "media-control":
        material = "clear"
    else:
        material = "regular"
    # This conditional recommendation is an author overlay, not a glass parameter.
    dimming = 0.35 if (material == "clear" and request.bright_media
                       and not request.existing_dimming) else None
    return {
        "material": material,
        "author_dimming": dimming,
        "emphasize_boundary": request.increase_contrast,
        "elastic_motion": not request.reduce_motion and material in {"clear", "regular"},
    }
