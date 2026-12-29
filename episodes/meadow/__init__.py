"""A glyph-built 3D dawn garden of fifteen lilies."""
import numpy as np

from engine import renderer, sampling
from engine.episode import Episode
from engine.geometry import Part
from engine.lighting import Lights
from engine.timeline import Cue
from episodes.lily import atmosphere, clouds, sky, sun
from episodes.lily import Lily
from episodes.lily import lower_petal, spots
from episodes.meadow import distant, field, ground


class Meadow(Episode):
    title = "for My Vicky: 527 lilies"
    parts = [
        Part("sky", "sky", glyph=0.071, density=0.78, relief=0.08),
        Part("atmosphere", "atmosphere", glyph=0.045, density=0.86,
             relief=0.12),
        Part("sun", "sun", glyph=0.038, density=0.9, relief=0.2),
        Part("clouds", "cloud", glyph=0.041, density=0.84, relief=0.1),
        Part("ground", "ground", glyph=0.051, density=0.98, relief=0.12),
        Part("distant_stems", "leaf", glyph=0.019, lift=1.3, thin=True),
        Part("distant_leaves", "leaf", glyph=0.019, density=0.85),
        Part("distant_petals", "petal", glyph=0.019, density=0.9),
        Part("distant_centers", "pollen", glyph=0.016, density=0.85),
        Part("stem", "leaf", glyph=0.03, lift=1.35, thin=True),
        Part("leaves", "leaf", glyph=0.031),
        Part("sepals", "leaf", glyph=0.027),
        Part("petals", "petal", glyph=0.031),
        Part("lower_petal", "petal", glyph=0.031),
        Part("spots", "spot", glyph=0.018, lift=1.25, single=True, chars="o"),
        Part("stamens", "pollen", glyph=0.023, lift=1.25, thin=True),
    ]
    palette = dict(Lily.palette)
    palette["ground"] = ((0.008, 0.055, 0.028), (0.075, 0.24, 0.085),
                         (0.43, 0.57, 0.17))
    palette["spot"] = ((0.12, 0.075, 0.07), (0.34, 0.19, 0.15),
                       (0.59, 0.38, 0.28))
    lights = Lights(key=(-0.48, 0.9, 0.72), key_gain=1.18,
                    ambient=0.27, rim=0.82, span=12.0)
    light_target = (0.0, -0.3, -2.0)
    duration = 15.0
    rest_time = 11.0
    fill = 0.12
    glow, halo = 0.23, 0.94
    formed = False
    drift_share = 0.0

    def cues(self):
        return [
            Cue(0.0, sky.geometry, "revealing the dawn over the garden"),
            Cue(1.4, ground.geometry, "rolling out the glyph meadow"),
            Cue(2.4, distant.geometry, "revealing five hundred twelve new lilies"),
            Cue(5.5, field.plant_geometry, "opening the detailed foreground"),
            Cue(6.0, sampling.lay_text, "typesetting the 3D garden"),
            Cue(12.2, renderer.Studio.render_frame, "rendering the meadow"),
        ]

    def pose(self, t):
        plants = field.plant_geometry(t)
        small_plants = distant.geometry(t)
        sky_points = sky.geometry(t)
        sky_points[..., 2] -= 16.5
        atmosphere_points = atmosphere.geometry(t)
        sun_points = sun.geometry(t)
        clouds_points = clouds.geometry(t)
        for background in (atmosphere_points, sun_points, clouds_points):
            background[..., 2] -= 13.0
        return {
            "sky": sky_points,
            "atmosphere": atmosphere_points,
            "sun": sun_points,
            "clouds": clouds_points,
            "ground": ground.geometry(t),
            **plants,
            **small_plants,
        }

    def births(self):
        return {
            "sky": sky.births(),
            "atmosphere": atmosphere.births(),
            "sun": sun.births(),
            "clouds": clouds.births(),
            "ground": ground.births(),
            **field.births(),
            **distant.births(),
        }

    def tones(self):
        return {
            "sky": sky.tones(),
            "atmosphere": atmosphere.tones(),
            "sun": sun.tones(),
            "clouds": clouds.tones(),
            "ground": ground.tones(),
            **field.tones(),
            **distant.tones(),
        }

    def camera(self, t):
        rise = 0.05 * np.sin(t * 0.2)
        eye = np.array([0.0, 3.1 + rise, 10.8])
        aim = np.array([0.0, -0.50, -2.3])
        return eye, aim, 0.0
