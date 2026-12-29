"""Six broad tepals with open faces, cupped bases, and curled tips."""
import numpy as np

from engine.geometry import lerp, smooth

COUNT = 6
ACROSS = 44
LENGTH = 38


def geometry(bloom, t):
    k = np.linspace(0, 1, COUNT)[:, None, None]
    s = np.linspace(-1, 1, ACROSS)[None, :, None]
    v = np.linspace(0, 1, LENGTH)[None, None, :]
    opening = smooth(0.0, 0.62, bloom - 0.28 * (1 - k))

    outer = (np.arange(COUNT) % 2 == 0)[:, None, None]
    target_lean = np.where(outer, 1.18, 1.02)[:, :, :]
    lean = lerp(0.08, target_lean, k ** 1.3) * lerp(0.18, 1.0, opening)
    cup = lerp(1.3, 0.92, k ** 0.8) * np.exp(-v * lerp(12.0, 4.2, k))
    reflex = smooth(0.56, 1.0, v) * lerp(0.08, 1.18, k) * opening
    reflex = reflex * (0.58 + 0.82 * s ** 2)
    folded = 0.58 * smooth(0.22, 1.0, v) * k ** 0.45 * (1 - opening)
    angle = lean + (1 - lean / 1.55) * cup + reflex - folded

    length = lerp(0.98, 1.16, k) * (1 - 0.19 * np.abs(s) ** 2.4)
    step = length / v.size
    radius = np.cumsum(np.sin(angle) * step, axis=2)
    height = np.cumsum(np.cos(angle) * step, axis=2)
    spread = lerp(1.08, 0.70, k ** 0.72)
    azimuth = np.arange(COUNT)[:, None, None] * (2 * np.pi / COUNT) + 0.2
    azimuth = azimuth + s * spread

    ripple = np.sin(5.5 * s + 8.0 * k + 0.75 * t) * v ** 3 * k
    radius = radius * (1 + 0.06 * s) + 0.024 * ripple
    radius += 0.14 * k * smooth(0, 0.32, v) * (1 - opening)
    height += 0.035 * ripple - 0.07 * k
    return np.stack([radius * np.sin(azimuth), height,
                     radius * np.cos(azimuth)], -1)


def births():
    k = np.linspace(0, 1, COUNT)[:, None, None]
    s = np.linspace(-1, 1, ACROSS)[None, :, None]
    v = np.linspace(0, 1, LENGTH)[None, None, :]
    return 2.0 + 2.25 * k ** 0.85 + 0.78 * v + 0.14 * np.abs(s)


def tones():
    k = np.linspace(0, 1, COUNT)[:, None, None]
    s = np.linspace(-1, 1, ACROSS)[None, :, None]
    v = np.linspace(0, 1, LENGTH)[None, None, :]
    rim = smooth(0.78, 1.0, v) + 0.48 * smooth(0.74, 1.0, np.abs(s))
    return np.clip(0.08 + 0.56 * k * v + 0.48 * rim, 0, 1)
