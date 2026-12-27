"""The two pictures of the exercise A1_first_loop: floor tiles and the side of a wooden box. Own work, made with numbers only.

    python3 A1/A1_exercise_textures.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "webots_exercises/A1_first_loop/protos/textures"
rng = np.random.default_rng(1)


def grain(h, w, along, strength):
    """Fine lines like in wood: noise that is long in one direction."""
    a = np.kron(rng.normal(size=(h, w // along + 1)), np.ones((1, along)))[:, :w]
    a = np.asarray(Image.fromarray((a * 40 + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), float)
    return (a - a.mean()) * strength


def save(rgb, name):
    Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).save(OUT / name, quality=88)
    print(name)


# FIGURE tiles.jpg: two by two tiles, light and a little darker, with thin joints
n = 256
floor = np.zeros((n, n, 3))
for i in range(2):
    for j in range(2):
        floor[i * n // 2:(i + 1) * n // 2, j * n // 2:(j + 1) * n // 2] = (222, 214, 200) if (i + j) % 2 else (190, 201, 208)
floor += rng.normal(0, 2.5, (n, n, 1))
for k in (0, n // 2):
    floor[k:k + 2] = floor[:, k:k + 2] = (150, 155, 160)
save(floor, "tiles.jpg")

# FIGURE crate.jpg: a box of five boards in a frame, with nails
n = 256
crate = np.zeros((n, n, 3)) + (196, 150, 96) + grain(n, n, 32, 0.45)[:, :, None] * (1, 0.85, 0.6)
for k in range(1, 5):
    crate[k * n // 5 - 1:k * n // 5 + 2] = (96, 66, 36)
f = 30
frame = np.zeros((n, n), bool)
frame[:f], frame[-f:], frame[:, :f], frame[:, -f:] = True, True, True, True
wood = np.zeros((n, n, 3)) + (171, 124, 74)
wood += np.where(np.arange(n)[:, None] // f % 8 == 0, 1, 1)[:, :, None] * grain(n, n, 32, 0.4)[:, :, None] * (1, 0.85, 0.6)
crate[frame] = wood[frame]
for a in (f, n - f):
    crate[a - 1:a + 1, f:n - f] = crate[f:n - f, a - 1:a + 1] = (92, 62, 34)
y, x = np.mgrid[:n, :n]
for cy in (f // 2, n - f // 2):
    for cx in (f // 2, n // 2, n - f // 2):
        crate[(y - cy) ** 2 + (x - cx) ** 2 < 10] = (70, 66, 62)
save(crate, "crate.jpg")
