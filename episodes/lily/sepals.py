"""Three pointed sepals cradle the lily's flower head."""
import numpy as np

from engine.geometry import lerp

COUNT = 3
POINTS = 34
ACROSS = 13


def geometry(bloom):
    angle = np.arange(COUNT)[:, None, None] * 2 * np.pi / COUNT + 0.25
    u = np.linspace(0, 1, POINTS)[None, :, None]
    s = np.linspace(-1, 1, ACROSS)[None, None, :]
    width = 0.14 * np.sin(np.pi * (0.12 + 0.88 * u)) ** 0.9
    radius = 0.055 + 0.48 * u * lerp(0.72, 1.0, bloom)
    y = -0.06 - 0.10 * np.sin(np.pi * u) - 0.19 * u ** 2 * bloom
    x = radius * np.sin(angle) + s * width * np.cos(angle)
    z = radius * np.cos(angle) - s * width * np.sin(angle)
    return np.stack([x, y + 0 * x, z], -1)


def births():
    u = np.linspace(0, 1, POINTS)[None, :, None]
    return 2.6 + 0.9 * u + np.zeros((COUNT, POINTS, ACROSS))


def tones():
    return np.full((COUNT, POINTS, ACROSS), 0.38)
