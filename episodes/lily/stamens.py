"""Five arched anthers surround the long, forward-facing style."""
import numpy as np

from engine.geometry import tube

COUNT = 6
POINTS = 88
SIDES = 18


def geometry(t):
    u = np.linspace(0, 1, POINTS)
    paths = []
    for index in range(COUNT):
        angle = 2 * np.pi * index / 5 + 0.32
        length = 0.62 if index == 5 else 0.46 + 0.045 * np.sin(index * 2.1)
        reach = 0.25 if index == 5 else 0.30
        x = reach * u ** 1.65 * np.cos(angle)
        z = reach * u ** 1.65 * np.sin(angle)
        y = 0.015 + length * u + 0.055 * u ** 2
        y += 0.012 * np.sin(t + index) * u
        radius = 0.014 if index < 5 else 0.019
        paths.append(tube(np.stack([x, y, z], -1), radius))
    return np.stack(paths)


def births():
    u = np.linspace(0, 1, POINTS)[None, :, None]
    return 3.7 + 0.85 * u + np.zeros((COUNT, POINTS, SIDES))


def tones():
    return np.full((COUNT, POINTS, SIDES), 0.72)
