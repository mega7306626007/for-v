"""Tiny, individually typeset freckles clustered around the lily throats."""
import numpy as np

from episodes.lily import petals

SPOT_ROWS = 5
SPOT_COLUMNS = 3
PETALS = (0, 1, 2, 3, 4, 5)
PATCH = 5


def geometry(bloom, t):
    surface = petals.geometry(bloom, t)
    grid = np.linspace(-1.0, 1.0, PATCH)
    spots = []
    for petal_index in PETALS:
        for across in (-0.38, 0.0, 0.38):
            i = int(round((across + 1) * 0.5 * (petals.ACROSS - 1)))
            for along in (0.23, 0.32, 0.41, 0.50, 0.59):
                j = int(round(along * (petals.LENGTH - 1)))
                center = surface[petal_index, i, j]
                tangent = surface[petal_index, i, min(j + 1, petals.LENGTH - 1)]
                tangent -= surface[petal_index, i, max(j - 1, 0)]
                side = surface[petal_index, min(i + 1, petals.ACROSS - 1), j]
                side -= surface[petal_index, max(i - 1, 0), j]
                tangent /= max(np.linalg.norm(tangent), 1e-8)
                side -= tangent * np.dot(tangent, side)
                side /= max(np.linalg.norm(side), 1e-8)
                normal = np.cross(tangent, side)
                normal /= max(np.linalg.norm(normal), 1e-8)
                a = grid[:, None, None] * 0.035
                b = grid[None, :, None] * 0.025
                point = center + a * tangent + b * side + 0.004 * normal
                spots.append(np.broadcast_to(point, (PATCH, PATCH, 3)).copy())
    return np.stack(spots)


def births():
    index = np.arange(len(PETALS) * SPOT_ROWS * SPOT_COLUMNS)
    start = (5.0 + 0.28 * (index % SPOT_COLUMNS) / SPOT_COLUMNS)[:, None, None]
    return start + np.zeros((len(index), PATCH, PATCH))


def tones():
    return np.full((len(PETALS) * SPOT_ROWS * SPOT_COLUMNS, PATCH, PATCH), 0.18)
