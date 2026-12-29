"""A broad, softly rolling 3D terrain sheet covered in meadow glyphs."""
import numpy as np

DEPTH_POINTS = 144
WIDTH_POINTS = 176


def height(x, z, t):
    y = -2.02 + 0.12 * np.sin(x * 0.42 + t * 0.06)
    y += 0.085 * np.sin(z * 0.54 + x * 0.16)
    return y + 0.035 * np.cos(z * 1.3 - x * 0.22)


def geometry(t):
    z = np.linspace(3.8, -21.0, DEPTH_POINTS)[:, None]
    x = np.linspace(-11.0, 11.0, WIDTH_POINTS)[None, :]
    z = np.broadcast_to(z, (DEPTH_POINTS, WIDTH_POINTS))
    x = np.broadcast_to(x, (DEPTH_POINTS, WIDTH_POINTS))
    return np.stack([x, height(x, z, t), z], -1)[None]


def births():
    depth = np.linspace(-1.0, 4.8, DEPTH_POINTS)[None, :, None]
    lateral = np.linspace(0, 1, WIDTH_POINTS)[None, None, :]
    return np.broadcast_to(
        depth + 0.24 * np.sin(lateral * 8 * np.pi),
        (1, DEPTH_POINTS, WIDTH_POINTS),
    ).copy()


def tones():
    depth = np.linspace(0.35, 0.96, DEPTH_POINTS)[:, None]
    width = np.linspace(0.0, 1.0, WIDTH_POINTS)[None, :]
    pattern = 0.16 + 0.6 * depth + 0.15 * np.sin(width * 9 * np.pi) ** 2
    return np.clip(pattern[None], 0, 1)
