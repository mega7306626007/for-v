# For My Vicky — A Lily Garden

An independent animated flower project using the same FORM//FLUX rendering
approach: curved 3D surfaces are sampled by arc length, then assembled from
individually lit, GPU-instanced code glyphs. The lily opens from a bud; touching
it transitions to a dawn meadow of 527 distinct lilies (512 in the distance,
15 detailed foreground blooms), built progressively from about 700,000 code
glyphs across the flowers and rolling ground.

The renderer, font, and episode source are included in this folder. This project
does not import from the parent FORM//FLUX directory. The browser experience is
a static site with no external JavaScript libraries or backend.

The lily's petals, lower-front tepal, petal freckles, stamens, sepals, leaves,
and stem each have their own geometry module. Its curved sky, nested
atmospheric shells, volumetric sun, and layered 3D clouds are separate glyph
surfaces. The meadow has independent ground and field modules and reuses the
lily features to build its flowers. Each small background bloom appears in a
staggered sequence of stem, leaves, petals, and center; the ground also types
in from front to back.

## Render the animations

Python 3.12, `uv`, and a graphics driver with OpenGL 4.1 are required to render
the videos. In PowerShell, from this folder:

```powershell
uv venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
.\.venv\Scripts\python.exe render.py all
```

The renderer writes two H.264 videos:

- `media/lily.mp4` — stem and leaves grow, the bud forms, and the lily blooms.
- `media/meadow.mp4` — a wide dawn garden of lilies and glyph-covered ground.

Use `render.py lily` or `render.py meadow` to render only one scene. No PNG
sequence or still image is generated.

## Run the site locally

After rendering, start a static server in this folder:

```powershell
.\.venv\Scripts\python.exe -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000). Tap/click the flower or
**Touch the lily** to enter the meadow. Use **Back to one lily** to return.
Stop the server with `Ctrl+C`.

## Deploy

Upload this folder, including both files in `media/`, to any static web host.
There is no build step or server-side code required to play the animations.
