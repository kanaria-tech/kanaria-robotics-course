"""Makes the two cover pictures of the book, 190 x 240 mm at 300 dots per inch: book/fig/cover.jpg and book/fig/backcover.jpg.
Needs front_painting.jpg and back_painting.jpg in this folder (see README.md). The title and the names are set by LaTeX (book/matter.sty).
python3 source/cover/make_cover.py"""
from pathlib import Path
import numpy as np
from PIL import Image
from orange_swarm import draw

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "book" / "fig"
W, H = 2244, 2835
MM = W / 190


def stars(picture, places, seed=11):
    """Small faint stars. places: a function that says whether a star may stand at (x, y) in millimetres."""
    rng, a = np.random.default_rng(seed), np.asarray(picture, np.float32).copy()
    yy, xx = np.mgrid[-6:7, -6:7]
    for _ in range(420):
        x, y, size, light = rng.uniform(2, 188), rng.uniform(2, 78), rng.uniform(0.8, 1.7), rng.uniform(30, 125)
        if places(x, y) and rng.random() > y / 95:
            i, j = int(x * MM), int(y * MM)
            if 8 < i < W - 8 and 8 < j < H - 8:
                a[j - 6:j + 7, i - 6:i + 7] += (light * np.exp(-(xx ** 2 + yy ** 2) / (2 * size ** 2)))[..., None] * [0.95, 0.97, 1.0]
    return Image.fromarray(np.uint8(np.clip(a, 0, 255)))


def shade(picture, top, strength):
    """Darkens the lowest part for the names: from the height top (mm) down to the edge."""
    a = np.asarray(picture, np.float32)
    s = np.clip((np.arange(H) / MM - top) / (240 - top), 0, 1) ** 0.8 * strength
    return Image.fromarray(np.uint8(a * (1 - s[:, None, None]) + np.array([10, 12, 30]) * s[:, None, None]))


def smooth_sky(picture, box):
    """Takes the painted stars out of the box (mm): every row gets the colour between its two ends."""
    a = np.asarray(picture, np.float32).copy()
    x0, y0, x1, y1 = (int(v * MM) for v in box)
    for y in range(y0, y1):
        l, r = a[y - 4:y + 5, x0 - 40:x0].mean((0, 1)), a[y - 4:y + 5, x1:x1 + 40].mean((0, 1))
        s = np.linspace(0, 1, x1 - x0)[:, None]
        a[y, x0:x1] = l * (1 - s) + r * s
    return Image.fromarray(np.uint8(np.clip(a, 0, 255)))


def front():
    p = Image.open(HERE / "front_painting.jpg").convert("RGB")
    p = smooth_sky(p, (86, 5, 105, 17))
    p = stars(p, lambda x, y: not (y > 54 and (x < 44 or x > 140)))
    p = draw(p, 121.5 * MM, 47.2 * MM, 21.8 * MM, power=1.3)
    shade(p, 205, 0.62).save(OUT / "cover.jpg", quality=92, dpi=(300, 300), subsampling=0)


def back():
    p = Image.open(HERE / "back_painting.jpg").convert("RGB")
    p = stars(p, lambda x, y: True, seed=5)
    shade(p, 212, 0.5).save(OUT / "backcover.jpg", quality=92, dpi=(300, 300), subsampling=0)


if __name__ == "__main__":
    front()
    if (HERE / "back_painting.jpg").exists():
        back()
