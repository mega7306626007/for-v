"""Render the lily and meadow animations as independent H.264 videos."""
import argparse
import pathlib
import time

from engine.export import Mp4
from engine.renderer import HEIGHT, WIDTH, Studio
from episodes.lily import Lily
from episodes.meadow import Meadow

EPISODES = {"lily": Lily, "meadow": Meadow}
MEDIA = pathlib.Path(__file__).resolve().parent / "media"


def render(name, episode_type):
    studio = Studio(episode_type())
    MEDIA.mkdir(parents=True, exist_ok=True)
    destination = MEDIA / f"{name}.mp4"
    video = Mp4(destination, WIDTH, HEIGHT, studio.timeline.fps)
    started = time.time()
    print(f"{name}: {studio.text.count:,} glyphs", flush=True)
    for frame in range(studio.timeline.frames):
        video.write(studio.render_frame(frame))
        if frame % 30 == 29:
            print(
                f"{name}: {frame + 1}/{studio.timeline.frames}"
                f" frames, {time.time() - started:.0f}s",
                flush=True,
            )
    video.close()
    studio.ctx.release()
    print(f"Saved {destination}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=["all", *EPISODES], default="all",
                        nargs="?")
    args = parser.parse_args()
    selected = (
        EPISODES.items()
        if args.scene == "all"
        else [(args.scene, EPISODES[args.scene])]
    )
    for name, episode_type in selected:
        render(name, episode_type)


if __name__ == "__main__":
    main()
