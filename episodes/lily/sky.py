"""A curved atmospheric horizon built from individually lit glyphs."""
import numpy as np

WIDTH_POINTS = 112
HEIGHT_POINTS = 90


def geometry(t):
    x = np.linspace(-9.0, 9.0, WIDTH_POINTS)[:, None]
    y = np.linspace(-6.5, 8.0, HEIGHT_POINTS)[None, :]
    x = x + np.zeros((WIDTH_POINTS, HEIGHT_POINTS))
    y = y + np.zeros((WIDTH_POINTS, HEIGHT_POINTS))
    depth = -8.3 + 0.095 * x ** 2 + 0.028 * (y - 1.0) ** 2
    depth += 0.18 * np.sin(x * 0.29 + t * 0.04) * np.cos(y * 0.23)
    return np.stack([x, y, depth], -1)[None]


def births():
    return np.full((1, WIDTH_POINTS, HEIGHT_POINTS), -4.0)


def tones():
    vertical = np.linspace(0, 1, HEIGHT_POINTS)[None, None, :]
    return np.broadcast_to(
        0.96 - 0.88 * vertical, (1, WIDTH_POINTS, HEIGHT_POINTS)
    ).copy()
