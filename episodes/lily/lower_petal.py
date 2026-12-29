"""One forward-facing tepal fills the lower edge of the single lily's bloom."""
from episodes.lily import petals


def geometry(bloom, t):
    points = petals.geometry(bloom, t)[:1].copy()
    points[..., 0] *= 0.88
    points[..., 1] -= 0.13
    points[..., 2] += 0.16
    return points


def births():
    return petals.births()[:1].copy() + 0.18


def tones():
    return petals.tones()[:1].copy()
