"""The main stem: a slightly bent, tapered tube of flowing glyphs."""
import numpy as np

from engine.geometry import smooth, tube

POINTS = 96
SIDES = 18


def geometry(t):
    y = np.linspace(-1.95, 0.035, POINTS)
    bend = 0.12 * np.sin(1.15 * y) + 0.016 * np.sin(0.72 * t) * y
    path = np.stack([bend, y, 0.045 * np.cos(1.3 * y) - 0.04], -1)
    radius = 0.038 + 0.048 * smooth(-0.3, 0.03, y)
    return tube(path, radius)[None]


def births():
    u = np.linspace(0, 1, POINTS)[None, :, None]
    return -1.0 + 1.55 * u + np.zeros((1, POINTS, SIDES))


def tones():
    return np.full((1, POINTS, SIDES), 0.28)
