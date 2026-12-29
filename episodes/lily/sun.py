"""A small, bright 3D sun made from the same code glyphs as the lily."""
import numpy as np

from engine.geometry import ellipsoid

WIDTH_POINTS = 80
HEIGHT_POINTS = 56


def geometry(t):
    pulse = 1 + 0.018 * np.sin(t * 0.7)
    x = 1.22 + 0.04 * np.sin(t * 0.12)
    y = 1.10 + 0.035 * np.sin(t * 0.18)
    surface = ellipsoid(
        [x, y, -5.43],
        [0.29 * pulse, 0.29 * pulse, 0.25],
        WIDTH_POINTS,
        HEIGHT_POINTS,
    )
    return surface[None]


def births():
    return np.full((1, WIDTH_POINTS, HEIGHT_POINTS), -3.0)


def tones():
    vertical = np.linspace(0.38, 0.96, HEIGHT_POINTS)[None, None, :]
    longitude = np.cos(np.linspace(-np.pi, np.pi, WIDTH_POINTS))[None, :, None]
    tone = vertical + 0.12 * longitude
    return np.broadcast_to(tone, (1, WIDTH_POINTS, HEIGHT_POINTS)).copy()
