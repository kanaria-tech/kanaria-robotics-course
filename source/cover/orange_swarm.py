"""The light show on the cover: an orange with two leaves and its white blossom, drawn by a swarm of drones. Every point is one drone.
draw(picture, x, y, r) adds the show to a picture: (x, y) is the middle of the orange and r its radius, in pixels.
Run it alone for a test on a dark ground: python3 orange_swarm.py out.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter

RIM = 92                                  # drones along the edge of the orange
GOLDEN = np.pi * (3 - 5 ** 0.5)          # the angle between two neighbours in a sunflower: fills a circle evenly
WARM, DEEP, LIGHT = np.array([255, 138, 10]), np.array([244, 82, 0]), np.array([255, 190, 60])
GREEN, YOUNG = np.array([52, 190, 84]), np.array([170, 235, 110])
WHITE, CREAM, YELLOW = np.array([236, 244, 255]), np.array([255, 250, 226]), np.array([255, 208, 40])


def spread(n, inside, gap, rng):
    """At most n random places in the square -1..1 for which inside(x, y) is true, none closer than gap to another one."""
    out = []
    for p in rng.uniform(-1, 1, (n * 400, 2)):
        if inside(*p) and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
            if len(out) == n:
                break
    return np.array(out)


def half_width(x, length, width):
    """Half the width of a leaf or petal at the place x: round at the foot, pointed at the end."""
    s = np.clip(x / length, 0, 1)
    return width * 2.02 * s ** 0.62 * (1 - s) ** 0.72


def edge(length, width, gap, start=0.0):
    """Drones along the edge of a leaf or petal, gap apart, from x = start to the point and back."""
    x = np.concatenate([np.linspace(start, length, 400), np.linspace(length, start, 400)])
    y = half_width(x, length, width) * np.repeat([1, -1], 400)
    way = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
    at = np.linspace(0, way[-1], int(way[-1] / gap) + 1)
    return np.stack([np.interp(at, way, x), np.interp(at, way, y)], 1)


def turn(p, degrees):
    a = np.radians(degrees)
    return p @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])


def drones(left=True, seed=4):
    """All drones as (x, y, size, colour). Unit: the radius of the orange. y points up. left: the blossom is on the left side."""
    rng = np.random.default_rng(seed)
    out = []
    middle, petals = np.array([1.02, -0.42]), [124 + 72 * k for k in range(5)]            # exactly five petals
    if left:
        middle, petals = middle * [-1, 1], [180 - a for a in petals]
    petal = lambda x, y: 0 < x < 0.88 and abs(y) < half_width(x, 0.88, 0.20) + 0.05

    def under_blossom(p):
        d = p - middle
        return np.hypot(*d) < 0.24 or any(petal(*turn(d[None], -a)[0]) for a in petals)

    n = 540                                                                             # the orange
    for k in range(n):
        q = 0.945 * np.sqrt((k + 0.5) / (n - RIM)) * np.array([np.cos(k * GOLDEN), np.sin(k * GOLDEN)])
        if k >= n - RIM:                                                                # the last ones fly along the edge
            q = np.array([np.cos(k * 2 * np.pi / RIM), np.sin(k * 2 * np.pi / RIM)])
        if under_blossom(q):
            continue
        light = np.clip(1.15 - np.hypot(q[0] + 0.36, q[1] - 0.40) / 1.05, 0, 1)         # light from the upper left
        c = DEEP + (WARM - DEEP) * min(1, 1.7 * light) + (LIGHT - WARM) * max(0, light - 0.62) * 2.2
        out.append((*q, 1.0, c))
    for a, l, w, foot in ((150, 1.00, 0.21, (-0.02, 1.16)), (28, 0.86, 0.19, (0.04, 1.17))):          # two leaves
        inner = lambda x, y: 0.07 < x < l - 0.05 and 0.045 < abs(y) < half_width(x, l, w) - 0.05
        rows = [(edge(l, w, 0.056), YOUNG), (np.stack([np.arange(0.06, l - 0.03, 0.06), np.zeros(len(np.arange(0.06, l - 0.03, 0.06)))], 1), YOUNG),
                (spread(90, inner, 0.060, rng), GREEN)]
        for places, colour in rows:
            out += [(*(turn(p[None], a)[0] + foot), 0.86, colour) for p in places if p[0] > 0.03]
    out += [(0.01, 1.03 + 0.05 * k, 0.86, GREEN) for k in range(3)]                     # the stem
    for a in petals:                                                                    # the blossom
        inner = lambda x, y: 0.20 < x < 0.80 and abs(y) < half_width(x, 0.86, 0.185) - 0.052
        for p in edge(0.86, 0.185, 0.050, 0.20):
            out.append((*(turn(p[None], a)[0] + middle), 0.95, WHITE))
        for p in spread(60, inner, 0.064, rng):
            out.append((*(turn(p[None], a)[0] + middle), 0.80, CREAM * (0.62 + 0.3 * p[0])))
    for k in range(20):                                                                 # stamens
        b = 0.165 * np.sqrt((k + 0.5) / 20)
        out.append((middle[0] + b * np.cos(k * GOLDEN), middle[1] + b * np.sin(k * GOLDEN), 0.95, YELLOW))
    return out


def draw(picture, x, y, r, power=1.0, left=True):
    """Adds the light of all drones to the picture."""
    w, h = picture.size
    glow = np.zeros((h, w, 3), np.float32)
    core = max(1.2, r * 0.0165)                                                         # radius of one point
    m = int(core * 4) + 2
    for px, py, size, colour in drones(left):
        cx, cy = x + r * px, y - r * py
        i, j = int(cx), int(cy)
        if not (m < i < w - m - 1 and m < j < h - m - 1):
            continue
        yy, xx = np.mgrid[j - m:j + m + 1, i - m:i + m + 1]
        d = np.hypot(xx - cx, yy - cy) / (core * size)
        point = np.clip(1.6 - d, 0, 1)[..., None]
        white = np.clip(0.75 - d, 0, 1)[..., None] * 0.30                               # the middle of a lamp is a little whiter
        glow[j - m:j + m + 1, i - m:i + m + 1] += point * (colour * (1 - white) + 255 * white)
    lamp = Image.fromarray(np.clip(glow, 0, 255).astype(np.uint8))
    halo = np.asarray(lamp.filter(ImageFilter.GaussianBlur(core * 3.0)), np.float32) * 0.95
    haze = np.asarray(lamp.filter(ImageFilter.GaussianBlur(core * 14)), np.float32) * 0.55
    ground = np.asarray(picture.convert("RGB"), np.float32)
    lamp = np.asarray(lamp, np.float32)
    cover = np.clip(lamp.max(axis=2, keepdims=True) / 235 * power, 0, 1)                # a lamp hides the sky behind it, so its colour stays pure
    air = np.clip((halo + haze) * power, 0, 255)
    out = 255 - (255 - ground * (1 - 0.45 * air.max(axis=2, keepdims=True) / 255)) * (255 - air * 0.8) / 255
    pure = lamp / np.maximum(lamp.max(axis=2, keepdims=True), 1) * 255
    return Image.fromarray(np.uint8(np.clip(out * (1 - cover) + pure * cover, 0, 255)))


if __name__ == "__main__":
    test = Image.new("RGB", (1500, 1300), (10, 18, 48))
    draw(test, 640, 720, 360).save(sys.argv[1])
    print(len(drones()), "drones")
