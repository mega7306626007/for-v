"""Five long, pointed leaves spiral up the stem."""
import numpy as np

POINTS = 72
ACROSS = 27


def geometry(t):
    blades = np.array([
        [-1.52, -1.40, 0.62, 0.43],
        [-1.25, 1.12, 0.82, 0.48],
        [-0.98, 2.82, 0.70, 0.56],
        [-0.73, -0.52, 0.62, 0.62],
        [-0.48, 1.96, 0.48, 0.70],
    ])
    y0, heading, size, lift = blades.T[:, :, None, None]
    u = np.linspace(0, 1, POINTS)[None, :, None]
    s = np.linspace(-1, 1, ACROSS)[None, None, :]
    width = 0.205 * np.sin(np.pi * u ** 0.78) ** 0.82
    width *= 1 + 0.045 * np.abs((u * 13) % 1 - 0.5)
    out = u + 0.045 * np.abs(s) * (1 - u)
    up = lift * np.sin(1.65 * u) - 0.56 * u ** 2.45
    up = up + 0.22 * width * np.abs(s)
    up = up + 0.018 * np.sin(1.1 * t + 3.5 * u)
    sin, cos, side = np.sin(heading), np.cos(heading), s * width
    x = size * (out * sin + side * cos) + 0.11 * np.sin(1.2 * y0)
    z = size * (out * cos - side * sin)
    return np.stack([x, y0 + size * up, z], -1)


def births():
    u = np.linspace(0, 1, POINTS)[None, :, None]
    start = np.array([1.0, 1.35, 0.9, 0.65, 0.5])[:, None, None]
    return start + 1.05 * u + np.zeros((5, POINTS, ACROSS))


def tones():
    edge = np.abs(np.linspace(-1, 1, ACROSS))[None, None, :]
    vein = np.clip(0.12 + 0.8 * (1 - edge), 0, 1)
    return vein + np.zeros((5, POINTS, ACROSS))
