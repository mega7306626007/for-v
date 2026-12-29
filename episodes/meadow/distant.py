"""Five hundred small, spaced lily silhouettes extend the garden into depth."""
import numpy as np

from engine.geometry import tube
from episodes.meadow import ground

ROWS = 32
COLUMNS = 16
FLOWERS = ROWS * COLUMNS
PETALS_PER_FLOWER = 6
PETAL_U = 9
PETAL_V = 5
STEM_U = 8
STEM_V = 6
LEAF_U = 7
LEAF_V = 4
CENTER_U = 5
CENTER_V = 5


def _layout():
    rng = np.random.default_rng(42)
    row = np.repeat(np.arange(ROWS), COLUMNS)
    column = np.tile(np.arange(COLUMNS), ROWS)
    z = -6.75 - row * 0.45 + rng.uniform(-0.06, 0.06, FLOWERS)
    depth = 10.8 - z
    half_width = 0.13 * depth
    x = -half_width + 2 * half_width * column / (COLUMNS - 1)
    spacing = 2 * half_width / (COLUMNS - 1)
    x += rng.uniform(-0.12, 0.12, FLOWERS) * spacing
    scale = 0.0085 * depth * rng.uniform(0.91, 1.09, FLOWERS)
    yaw = rng.uniform(-0.24, 0.24, FLOWERS)
    return x, z, scale, yaw, row, column


def _flower_centers(t):
    x, z, scale, yaw, _, _ = _layout()
    y = ground.height(x, z, t)
    depth = 10.8 - z
    stem_height = 0.30 + 0.006 * depth
    head_y = y + stem_height
    return x, y, z, head_y, scale, yaw, stem_height


def geometry(t):
    x, y, z, head_y, scale, yaw, stem_height = _flower_centers(t)

    petal_index = np.repeat(np.arange(FLOWERS), PETALS_PER_FLOWER)
    tepal = np.tile(np.arange(PETALS_PER_FLOWER), FLOWERS)
    angle = yaw[petal_index] + tepal * (2 * np.pi / PETALS_PER_FLOWER)
    u = np.linspace(0, 1, PETAL_U)[None, :, None]
    across = np.linspace(-1, 1, PETAL_V)[None, None, :]
    tepal_length = 0.82 * (1.0 + 0.08 * (tepal % 2))
    radius = u * tepal_length[:, None, None]
    width = 0.22 * np.sin(np.pi * u) * tepal_length[:, None, None]
    s = scale[petal_index, None, None]
    a = angle[:, None, None]
    px = x[petal_index, None, None] + s * (
        radius * np.sin(a) + across * width * np.cos(a)
    )
    pz = z[petal_index, None, None] + s * (
        radius * np.cos(a) - across * width * np.sin(a)
    )
    py = head_y[petal_index, None, None] + s * (
        0.06 * np.sin(np.pi * u) - 0.035 * across ** 2
    )
    distant_petals = np.stack([px, py, pz], -1)

    stems = []
    for index in range(FLOWERS):
        path_y = y[index] + np.linspace(0, stem_height[index], STEM_U)
        path_x = x[index] + 0.025 * scale[index] * np.sin(
            np.linspace(0, np.pi, STEM_U) + t * 0.16
        )
        path_z = np.full(STEM_U, z[index])
        stems.append(tube(np.stack([path_x, path_y, path_z], -1),
                          0.025 * scale[index], STEM_V))
    distant_stems = np.stack(stems)

    leaf_u = np.linspace(0, 1, LEAF_U)[None, :, None]
    leaf_s = np.linspace(-1, 1, LEAF_V)[None, None, :]
    leaf_index = np.repeat(np.arange(FLOWERS), 2)
    leaf_side = np.tile(np.array([-1.0, 1.0]), FLOWERS)
    leaf_heading = yaw[leaf_index] + leaf_side * 1.0
    leaf_scale = scale[leaf_index, None, None]
    leaf_width = 0.16 * np.sin(np.pi * leaf_u)
    reach = 0.60 * leaf_u
    lx = x[leaf_index, None, None] + leaf_scale * (
        reach * np.sin(leaf_heading[:, None, None])
        + leaf_s * leaf_width * np.cos(leaf_heading[:, None, None])
    )
    lz = z[leaf_index, None, None] + leaf_scale * (
        reach * np.cos(leaf_heading[:, None, None])
        - leaf_s * leaf_width * np.sin(leaf_heading[:, None, None])
    )
    ly = y[leaf_index, None, None] + leaf_scale * (
        0.035 + 0.11 * np.sin(np.pi * leaf_u) - 0.10 * leaf_u
        - 0.025 * leaf_s ** 2
    )
    ly += 0.46 * stem_height[leaf_index, None, None]
    distant_leaves = np.stack([lx, ly, lz], -1)

    center_surface = []
    sphere_u = np.linspace(-np.pi, np.pi, CENTER_U)[:, None]
    sphere_v = np.linspace(-np.pi / 2, np.pi / 2, CENTER_V)[None, :]
    for index in range(FLOWERS):
        r = 0.10 * scale[index]
        point = np.stack([
            r * np.cos(sphere_v) * np.sin(sphere_u),
            r * np.sin(sphere_v) * np.ones_like(sphere_u),
            r * np.cos(sphere_v) * np.cos(sphere_u),
        ], -1)
        point += [x[index], head_y[index], z[index]]
        center_surface.append(point)
    distant_centers = np.stack(center_surface)

    return {
        "distant_stems": distant_stems,
        "distant_leaves": distant_leaves,
        "distant_petals": distant_petals,
        "distant_centers": distant_centers,
    }


def births():
    _, _, _, _, row, column = _layout()
    rng = np.random.default_rng(108)
    start = (
        0.8 + 7.0 * row / (ROWS - 1)
        + 0.4 * column / (COLUMNS - 1)
        + rng.uniform(-0.2, 0.2, FLOWERS)
    )
    stem_rise = np.linspace(0, 0.55, STEM_U)[None, :, None]
    leaf_rise = np.linspace(0, 0.4, LEAF_U)[None, :, None]
    petal_rise = np.linspace(0, 0.42, PETAL_U)[None, None, :, None]
    tepal_delay = np.arange(PETALS_PER_FLOWER)[None, :, None, None] * 0.035
    petal_births = (
        start[:, None, None, None] + 0.95 + tepal_delay + petal_rise
        + np.zeros((FLOWERS, PETALS_PER_FLOWER, PETAL_U, PETAL_V))
    )
    return {
        "distant_stems": (
            start[:, None, None] - 0.55 + stem_rise
            + np.zeros((FLOWERS, STEM_U, STEM_V))
        ),
        "distant_leaves": (
            np.repeat(start, 2)[:, None, None] + 0.45 + leaf_rise
            + np.zeros((FLOWERS * 2, LEAF_U, LEAF_V))
        ),
        "distant_petals": petal_births.reshape(
            FLOWERS * PETALS_PER_FLOWER, PETAL_U, PETAL_V
        ),
        "distant_centers": (
            start[:, None, None] + 1.55
            + np.zeros((FLOWERS, CENTER_U, CENTER_V))
        ),
    }


def tones():
    petal_variation = 0.58 + 0.18 * np.sin(np.arange(FLOWERS) * 1.73)
    return {
        "distant_stems": np.full((FLOWERS, STEM_U, STEM_V), 0.28),
        "distant_leaves": np.broadcast_to(
            np.linspace(0.32, 0.68, LEAF_V)[None, None, :],
            (FLOWERS * 2, LEAF_U, LEAF_V),
        ).copy(),
        "distant_petals": np.broadcast_to(
            petal_variation[:, None, None, None],
            (FLOWERS, PETALS_PER_FLOWER, PETAL_U, PETAL_V),
        ).reshape(FLOWERS * PETALS_PER_FLOWER, PETAL_U, PETAL_V).copy(),
        "distant_centers": np.full((FLOWERS, CENTER_U, CENTER_V), 0.94),
    }
