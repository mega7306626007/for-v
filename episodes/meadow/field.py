"""A carefully staggered field of lilies, transformed from the lily modules."""
import numpy as np

from engine.geometry import rotate
from episodes.lily import leaves, lower_petal, petals, sepals, spots, stamens, stem

PLANTS = (
    (-1.75, 2.45, 0.64, -0.15),
    (0.00, 2.20, 0.72, 0.12),
    (1.72, 2.60, 0.63, -0.10),
    (-2.45, -0.40, 0.55, 0.18),
    (-0.95, -0.65, 0.59, -0.08),
    (0.75, -0.50, 0.61, 0.12),
    (2.35, -0.32, 0.56, -0.16),
    (-2.85, -3.50, 0.46, 0.10),
    (-1.28, -3.25, 0.49, -0.16),
    (0.38, -3.42, 0.48, 0.13),
    (2.18, -3.58, 0.45, -0.08),
    (-2.58, -6.60, 0.37, -0.12),
    (-0.88, -6.45, 0.39, 0.09),
    (0.95, -6.78, 0.36, -0.12),
    (2.62, -6.52, 0.35, 0.12),
)


def plant_geometry(t):
    flower_head = 1.22
    components = {
        "stem": stem.geometry(t),
        "leaves": leaves.geometry(t),
        "sepals": rotate(sepals.geometry(1.0), "x", flower_head),
        "petals": rotate(petals.geometry(1.0, t), "x", flower_head),
        "lower_petal": rotate(lower_petal.geometry(1.0, t), "x", flower_head),
        "spots": rotate(spots.geometry(1.0, t), "x", flower_head),
        "stamens": rotate(stamens.geometry(t), "x", flower_head),
    }
    stacked = {name: [] for name in components}
    for x, z, scale, heading in PLANTS:
        for name, base in components.items():
            points = rotate(base.copy(), "y", heading) * scale
            points[..., 0] += x
            points[..., 2] += z
            stacked[name].append(points)
    return {name: np.concatenate(sheets, axis=0)
            for name, sheets in stacked.items()}


def births():
    plants = np.asarray(PLANTS)
    start = 0.35 + (2.6 - plants[:, 1]) / 9.4 * 4.8
    bases = {
        "stem": stem.births(),
        "leaves": leaves.births(),
        "sepals": sepals.births(),
        "petals": petals.births(),
        "lower_petal": lower_petal.births(),
        "spots": spots.births(),
        "stamens": stamens.births(),
    }
    delays = {"stem": -0.3, "leaves": 0.35, "sepals": 0.8,
              "petals": 1.15, "lower_petal": 1.35,
              "spots": 1.55, "stamens": 1.8}
    return {
        name: np.concatenate(
            [values + start[index] + delays[name]
             for index in range(len(PLANTS))],
            axis=0,
        )
        for name, values in bases.items()
    }


def tones():
    one = {
        "stem": stem.tones(),
        "leaves": leaves.tones(),
        "sepals": sepals.tones(),
        "petals": petals.tones(),
        "lower_petal": lower_petal.tones(),
        "spots": spots.tones(),
        "stamens": stamens.tones(),
    }
    return {name: np.concatenate([values] * len(PLANTS), axis=0)
            for name, values in one.items()}
