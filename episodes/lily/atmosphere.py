"""The sun's warm, oval atmosphere floats in 3D behind the flower."""
import numpy as np

from engine.geometry import ellipsoid

WIDTH_POINTS = 72
HEIGHT_POINTS = 44
LAYERS = 3


def geometry(t):
    breathing = 1 + 0.025 * np.sin(t * 0.28)
    scales = ((0.76, 0.60, 0.09), (0.59, 0.47, 0.14),
              (0.43, 0.35, 0.19))
    shells = []
    for index, (rx, ry, rz) in enumerate(scales):
        center = [1.22 + 0.025 * index, 1.10, -5.90 + index * 0.16]
        radii = [rx * breathing, ry * breathing, rz]
        shells.append(ellipsoid(center, radii, WIDTH_POINTS, HEIGHT_POINTS))
    return np.stack(shells)


def births():
    start = np.array([-3.2, -3.05, -2.9])[:, None, None]
    return np.broadcast_to(start, (LAYERS, WIDTH_POINTS, HEIGHT_POINTS)).copy()


def tones():
    vertical = np.linspace(0.28, 0.92, HEIGHT_POINTS)[None, None, :]
    gain = np.array([0.58, 0.78, 1.0])[:, None, None]
    return np.broadcast_to(
        0.12 + vertical * gain, (LAYERS, WIDTH_POINTS, HEIGHT_POINTS)
    ).copy()
