"""The independently renderable, growing lily episode."""
import numpy as np

from engine import renderer, sampling
from engine.episode import Episode
from engine.geometry import Part, rotate, smooth
from engine.lighting import Lights
from engine.timeline import Cue
from episodes.lily import atmosphere, clouds, leaves, petals, sepals, sky
from episodes.lily import lower_petal, spots, stamens, stem, sun


class Lily(Episode):
    title = "for My Vicky: lily"
    parts = [
        Part("sky", "sky", glyph=0.071, density=0.78, relief=0.08),
        Part("atmosphere", "atmosphere", glyph=0.045, density=0.86,
             relief=0.12),
        Part("sun", "sun", glyph=0.038, density=0.9, relief=0.2),
        Part("clouds", "cloud", glyph=0.041, density=0.84, relief=0.1),
        Part("stem", "leaf", glyph=0.03, lift=1.35, thin=True),
        Part("leaves", "leaf", glyph=0.031),
        Part("sepals", "leaf", glyph=0.027),
        Part("petals", "petal", glyph=0.031),
        Part("lower_petal", "petal", glyph=0.031),
        Part("spots", "spot", glyph=0.018, lift=1.25, single=True, chars="o"),
        Part("stamens", "pollen", glyph=0.023, lift=1.25, thin=True),
    ]
    palette = {
        "sky": ((0.008, 0.025, 0.10), (0.10, 0.30, 0.62),
                (0.64, 0.82, 1.0)),
        "atmosphere": ((0.22, 0.06, 0.12), (0.78, 0.29, 0.12),
                       (1.0, 0.74, 0.36)),
        "sun": ((0.48, 0.15, 0.035), (1.0, 0.52, 0.11),
                (1.0, 0.95, 0.58)),
        "cloud": ((0.17, 0.22, 0.37), (0.56, 0.69, 0.85),
                  (0.90, 0.92, 0.95)),
        "leaf": ((0.012, 0.075, 0.038), (0.10, 0.31, 0.12),
                 (0.53, 0.70, 0.30)),
        "petal": ((0.20, 0.12, 0.13), (0.88, 0.79, 0.75),
                  (1.0, 0.98, 0.92)),
        "spot": ((0.12, 0.075, 0.07), (0.34, 0.19, 0.15),
                 (0.59, 0.38, 0.28)),
        "pollen": ((0.29, 0.095, 0.012), (0.95, 0.43, 0.035),
                   (1.0, 0.82, 0.18)),
    }
    lights = Lights(key=(-0.5, 0.92, 0.68), key_gain=1.12,
                    ambient=0.3, rim=0.76, span=3.4)
    light_target = (0.0, 0.2, 0.0)
    duration = 15.0
    rest_time = 11.0
    fill = 0.16
    glow, halo = 0.27, 1.0
    formed = False

    def cues(self):
        return [
            Cue(0.0, sky.geometry, "forming the dawn sky"),
            Cue(0.4, atmosphere.geometry, "layering the warm atmosphere"),
            Cue(0.7, sun.geometry, "shelving the golden sun in 3D"),
            Cue(1.0, clouds.geometry, "drifting the sculpted cloud layers"),
            Cue(0.8, stem.geometry, "growing the stem"),
            Cue(1.7, leaves.geometry, "unfurling the leaves"),
            Cue(2.7, petals.geometry, "forming the six lily tepals"),
            Cue(4.0, spots.geometry, "typing the petal freckles"),
            Cue(4.8, stamens.geometry, "raising the flower's stamens"),
            Cue(6.0, sampling.lay_text, "typesetting the 3D surfaces"),
            Cue(8.0, Lily.pose, "opening the lily"),
            Cue(12.2, renderer.Studio.render_frame, "rendering the bloom"),
        ]

    @staticmethod
    def bloom(t):
        return 0.12 + 0.88 * smooth(5.2, 11.2, t)

    def pose(self, t):
        bloom = self.bloom(t) + 0.012 * np.sin(t * 1.5)
        sway = 0.025 * np.sin(t * 0.8)
        head_tilt = 1.22 + 0.025 * np.sin(t * 0.55)
        head_parts = {
            "sepals": sepals.geometry(bloom),
            "petals": petals.geometry(bloom, t),
            "lower_petal": lower_petal.geometry(bloom, t),
            "spots": spots.geometry(bloom, t),
            "stamens": stamens.geometry(t),
        }
        for points in head_parts.values():
            points[...] = rotate(points, "x", head_tilt)
            points[..., 0] += sway
        sky_points = sky.geometry(t)
        atmosphere_points = atmosphere.geometry(t)
        sun_points = sun.geometry(t)
        clouds_points = clouds.geometry(t)
        leaves_points = leaves.geometry(t)
        leaves_points[..., 0] += sway * smooth(-1.9, -0.25, leaves_points[..., 1])
        stem_points = stem.geometry(t)
        stem_points[..., 0] += sway * smooth(-2.2, 0.1, stem_points[..., 1])
        return {
            "sky": sky_points,
            "atmosphere": atmosphere_points,
            "sun": sun_points,
            "clouds": clouds_points,
            "stem": stem_points,
            "leaves": leaves_points,
            **head_parts,
        }

    def births(self):
        n_sky = np.full((1, sky.WIDTH_POINTS, sky.HEIGHT_POINTS), -4.0)
        return {
            "sky": n_sky,
            "atmosphere": atmosphere.births(),
            "sun": sun.births(),
            "clouds": clouds.births(),
            "stem": stem.births(),
            "leaves": leaves.births(),
            "sepals": sepals.births(),
            "petals": petals.births(),
            "lower_petal": lower_petal.births(),
            "spots": spots.births(),
            "stamens": stamens.births(),
        }

    def tones(self):
        return {
            "sky": sky.tones(),
            "atmosphere": atmosphere.tones(),
            "sun": sun.tones(),
            "clouds": clouds.tones(),
            "stem": stem.tones(),
            "leaves": leaves.tones(),
            "sepals": sepals.tones(),
            "petals": petals.tones(),
            "lower_petal": lower_petal.tones(),
            "spots": spots.tones(),
            "stamens": stamens.tones(),
        }

    def camera(self, t):
        turn = 0.035 * np.sin(t * 0.12)
        rise = 0.11 + 0.06 * smooth(1.0, 8.5, t)
        eye = np.array([np.sin(turn) * 9.0, 1.3 + rise, np.cos(turn) * 9.0])
        aim = np.array([0.0, -0.15 + 0.08 * smooth(3.0, 10.0, t), 0.0])
        return eye, aim, 0.0
