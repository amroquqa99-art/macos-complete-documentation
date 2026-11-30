"""Independent resize-policy abstraction; not Apple's geometry algorithm.

Only documented pairwise priorities are encoded. Mixed constraint families
are intentionally unresolved. A client model is not a compositor integration.
"""
from dataclasses import dataclass
from enum import Enum


class Policy(str, Enum):
    NONE = "none"
    FRAME_RATIO = "frame-ratio"
    FRAME_INCREMENTS = "frame-increments"
    CONTENT_RATIO = "content-ratio"
    CONTENT_INCREMENTS = "content-increments"
    UNKNOWN = "unknown"


@dataclass
class ResizePolicy:
    frame: Policy = Policy.NONE
    content_ratio: bool = False
    content_increments: bool = False

    def set_frame(self, policy: Policy) -> None:
        if policy not in (Policy.NONE, Policy.FRAME_RATIO, Policy.FRAME_INCREMENTS):
            raise ValueError("not a frame policy")
        self.frame = policy

    def effective(self, *, interactive: bool) -> Policy:
        # Only ratio/increment rules are bypassed here; other size limits
        # and method-specific delegate callbacks are outside this model.
        if not interactive:
            return Policy.NONE
        if self.content_ratio and self.content_increments:
            return Policy.UNKNOWN
        if self.content_ratio:
            if self.frame == Policy.FRAME_INCREMENTS:
                return Policy.UNKNOWN
            return Policy.CONTENT_RATIO
        if self.content_increments:
            if self.frame == Policy.FRAME_RATIO:
                return Policy.UNKNOWN
            return Policy.CONTENT_INCREMENTS
        return self.frame


def delegate_decision(current, preconstrained_proposal, callback=None):
    """Accept a proposal already constrained by host; never predict re-clamp."""
    if callback is None:
        return preconstrained_proposal
    return callback(current, preconstrained_proposal)
