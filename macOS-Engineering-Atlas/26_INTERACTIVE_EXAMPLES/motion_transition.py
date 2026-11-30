"""Independent scalar transition model: linear fixture only, not Apple motion."""
from math import isfinite


class Transition:
    def __init__(self, value=0.0):
        if not isfinite(value):
            raise ValueError("nonfinite initial value")
        self.value = self.target = self.origin = float(value)
        self.now = self.start = self.duration = 0.0
        self.generation = 0
        self.active = False
        self.reduced = False
        self.events = []

    def _finish(self, status):
        if self.active:
            self.events.append((self.generation, status))
            self.active = False

    def advance(self, now):
        if not isfinite(now) or now < self.now:
            raise ValueError("clock must be finite and monotonic")
        self.now = now
        if self.active:
            fraction = min(1.0, (now - self.start) / self.duration)
            self.value = self.origin * (1 - fraction) + self.target * fraction
            if fraction == 1:
                self.value = self.target
                self._finish("completed")
        return self.value

    def retarget(self, target, duration, now):
        if not isfinite(target) or not isfinite(duration) or duration < 0:
            raise ValueError("invalid target or duration")
        self.advance(now)
        self._finish("superseded")
        self.generation += 1
        self.origin, self.target = self.value, float(target)
        self.start, self.duration = now, duration
        self.active = True
        if self.reduced or duration == 0 or self.origin == self.target:
            self.value = self.target
            self._finish("completed")
        return self.generation

    def cancel(self, now):
        self.advance(now)
        self._finish("cancelled")
        self.target = self.origin = self.value

    def set_reduced(self, enabled, now):
        self.advance(now)
        self.reduced = bool(enabled)
        if self.reduced and self.active:
            self.value = self.target
            self._finish("completed")

    def accept_completion(self, generation, now):
        """A callback cannot finish a newer or not-yet-due transition."""
        if generation != self.generation or not self.active:
            return False
        self.advance(now)
        return not self.active
