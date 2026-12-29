"""Small drifting cloud puffs are individually curved glyph surfaces."""
import numpy as np

from engine.geometry import ellipsoid

WIDTH_POINTS = 36
HEIGHT_POINTS = 22
LAYERS = (1.0, 0.78, 0.56)
PUFFS = (
    (-3.0, 1.20, 0.42, 0.15),
    (-2.1, 1.48, 0.52, 0.18),
    (-1.0, 1.24, 0.43, 0.15),
    (1.9, 1.42, 0.49, 0.17),
    (2.9, 1.18, 0.40, 0.14),
)


def geometry(t):
    wind = 0.08 * np.sin(t * 0.12)
    puffs = []
    for index, (x, y, width, height) in enumerate(PUFFS):
        for layer, scale in enumerate(LAYERS):
            center = [
                x + wind * (0.6 + index * 0.08),
                y + 0.035 * np.sin(t * 0.24 + index),
                -6.05 + layer * 0.09 - 0.03 * (index % 2),
            ]
            shape = ellipsoid(
                center,
                [width * scale, height * scale, 0.09 + 0.025 * layer],
                WIDTH_POINTS,
                HEIGHT_POINTS,
            )
            shape[..., 2] += 0.035 * np.sin(
                shape[..., 0] * 2.8 + shape[..., 1] + t * 0.18
            )
            puffs.append(shape)
    return np.stack(puffs)


def births():
    start = np.tile(-2.6 + 0.12 * np.arange(len(LAYERS)), len(PUFFS))
    return np.broadcast_to(
        start[:, None, None], (len(start), WIDTH_POINTS, HEIGHT_POINTS)
    ).copy()


def tones():
    vertical = np.linspace(0.28, 0.95, HEIGHT_POINTS)[None, None, :]
    layer = np.tile(np.array([0.55, 0.72, 0.90]), len(PUFFS))[:, None, None]
    return np.broadcast_to(
        0.12 + layer * vertical,
        (len(PUFFS) * len(LAYERS), WIDTH_POINTS, HEIGHT_POINTS)
    ).copy()
