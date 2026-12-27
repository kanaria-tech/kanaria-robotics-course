"""The five steps from a picture to a list of things. No network, no library: every rule stands here and can be read.

A picture has 96 rows with 128 pixels. A list of pixels starts at the top left and runs along the rows.
A black and white picture is a list of 96 whole numbers, one for each row. Each bit of such a number is one pixel. Then a computer can
compare a whole row with the row above it in one step.
"""
from math import atan2, degrees, sqrt
from random import Random

WIDTH, HEIGHT = 128, 96
MM = 1.5                                       # one pixel shows 1.5 mm x 1.5 mm on top of a biscuit
NORMAL = 4.0                                   # ms: with this exposure the camera gives the numbers of Webots without a change
NOISE = 6.0                                    # each number of each pixel is wrong by about this much, in every picture
                                               # to be fast, each picture takes a piece of one long list of random numbers

_dice = Random("noise")
_noise = [round(_dice.gauss(0, NOISE)) for _ in range(50021)]
_full = (1 << WIDTH) - 1


class Picture:
    """What the camera gives: three numbers for each pixel, red, green and blue, from 0 to 255."""

    def __init__(self, data, exposure=NORMAL, number=0):
        """data: 4 bytes for each pixel (blue, green, red, nothing). Longer exposure: larger numbers, but never more than 255."""
        start = Random(number).randrange(len(_noise))
        noise = (_noise[start:] + _noise[:start])[:3 * WIDTH * HEIGHT]
        gain = [round(v * exposure / NORMAL) + 60 for v in range(256)]
        clip = [min(255, max(0, v - 60)) for v in range(max(gain) + 200)]
        n = WIDTH * HEIGHT
        self.red, self.green, self.blue = ([clip[gain[v] + e] for v, e in zip(data[2 - k::4], noise[k * n:])] for k in range(3))
        self.brightness = [(r + g + b) // 3 for r, g, b in zip(self.red, self.green, self.blue)]


# ------------------------------------------------------------------ step 1: one number for each pixel
def numbers(picture, look_at):
    if look_at == "red minus blue":
        return [r - b for r, b in zip(picture.red, picture.blue)]
    return picture.brightness


# ------------------------------------------------------------------ step 2: which pixels belong to a thing?
def automatic(values):
    """The threshold of Otsu: try every threshold, and take the one that makes both groups as uniform as possible."""
    low, high = min(values), max(values)
    count = [0] * (high - low + 1)
    for v in values:
        count[v - low] += 1
    total, everything = len(values), sum(i * c for i, c in enumerate(count))
    best, answer, dark, dark_sum = -1.0, low, 0, 0
    for i, c in enumerate(count[:-1]):
        dark += c
        dark_sum += i * c
        light = total - dark
        between = dark * light * (dark_sum / dark - (everything - dark_sum) / light) ** 2      # large: the groups lie far apart
        if between > best:
            best, answer = between, low + i
    return answer


def above(values, threshold):
    """Black and white: a pixel above the threshold becomes 1 (white), all others become 0 (black)."""
    bits = "".join(["1" if v > threshold else "0" for v in values])
    return [int(bits[i:i + WIDTH], 2) for i in range(0, WIDTH * HEIGHT, WIDTH)]


# ------------------------------------------------------------------ step 3: rub out dots, fill gaps
def grow(rows):
    """Each white pixel makes its 8 neighbours white."""
    wide = [(r | r << 1 | r >> 1) & _full for r in rows]
    return [a | b | c for a, b, c in zip([0] + wide[:-1], wide, wide[1:] + [0])]


def shrink(rows):
    """Each black pixel makes its 8 neighbours black. The same as grow for the black ones. (Outside the picture there is no black: things at the border lose nothing there.)"""
    return [~r & _full for r in grow([~r & _full for r in rows])]


def clean(rows, n):
    """First shrink and grow: dots go away. Then grow and shrink: gaps go away. n times, so for dots and gaps up to 2 n pixels."""
    for step in [shrink] * n + [grow] * n + [grow] * n + [shrink] * n:
        rows = step(rows)
    return rows


# ------------------------------------------------------------------ step 4: which pixels hang together? step 5: measure
class Thing:
    """One group of white pixels that hang together, in millimetres."""

    def __init__(self, runs, picture):
        self.runs = runs                                       # (row, first pixel, last pixel), ...
        n = sx = sy = sxx = syy = sxy = light = 0
        for y, a, b in runs:
            k = b - a + 1
            m = (a + b) / 2
            n, sx, sy = n + k, sx + k * m, sy + k * y
            sxx, syy, sxy = sxx + k * (m * m + (k * k - 1) / 12), syy + k * y * y, sxy + k * m * y
            light += sum(picture.brightness[y * WIDTH + a:y * WIDTH + b + 1])
        cx, cy = sx / n, sy / n
        xx, yy, xy = sxx / n - cx * cx + 1 / 12, syy / n - cy * cy + 1 / 12, sxy / n - cx * cy
        root = sqrt((xx - yy) ** 2 + 4 * xy * xy)
        self.area = n * MM * MM                                # mm2
        self.light = light / n                                 # mean brightness, 0 to 255
        self.x, self.y = (cx + 0.5 - WIDTH / 2) * MM, (HEIGHT / 2 - cy - 0.5) * MM           # mm from the middle of the picture, y upwards
        self.length = 4 * sqrt((xx + yy + root) / 2) * MM      # mm: length and width of the ellipse with the same spread
        self.width = 4 * sqrt(max(0.0, xx + yy - root) / 2) * MM
        self.angle = degrees(atan2(-2 * xy, xx - yy)) / 2      # degrees: direction of the length, 0 is to the right, counter-clockwise
        self.full = n / around(runs)                           # part of the rubber band around the thing that it fills, 0 to 1
        self.holes = 0
        self.edge = any(y in (0, HEIGHT - 1) or a == 0 or b == WIDTH - 1 for y, a, b in runs)


def around(runs):
    """Area inside a rubber band around the thing, in pixels."""
    points = sorted({(x, y + d) for y, a, b in runs for x in (a, b + 1) for d in (0, 1)})
    hull = []
    for order in (points, points[::-1]):
        part = []
        for p in order:
            while len(part) > 1 and (part[-1][0] - part[-2][0]) * (p[1] - part[-2][1]) <= (part[-1][1] - part[-2][1]) * (p[0] - part[-2][0]):
                part.pop()
            part.append(p)
        hull += part[:-1]
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(hull, hull[1:] + hull[:1])) / 2


def groups(rows, corners):
    """The groups of white pixels that hang together: lists of runs (row, first pixel, last pixel). corners: do two pixels touch at a corner?"""
    root, before, runs = [], [], []

    def find(i):
        while root[i] != i:
            i = root[i]
        return i
    for y, row in enumerate(rows):
        now, text, a = [], bin(row)[2:].zfill(WIDTH) + "0", -1
        while True:
            a = text.find("1", a + 1)
            if a < 0:
                break
            b = text.find("0", a)
            me = len(root)
            root.append(me)
            runs.append((y, a, b - 1))
            for c, d, other in before:
                if c <= b - 1 + corners and d >= a - corners:
                    p, q = find(me), find(other)
                    root[max(p, q)] = min(p, q)
            now.append((a, b - 1, me))
            a = b
        before = now
    parts = {}
    for i, run in enumerate(runs):
        parts.setdefault(find(i), []).append(run)
    return list(parts.values())


def find_things(rows, picture):
    """All things in a black and white picture, the largest first."""
    things = [Thing(runs, picture) for runs in groups(rows, 1)]
    if things:
        owner = {(y, b + 1): t for t in things for y, a, b in t.runs}
        for hole in groups([~r & _full for r in rows], 0):
            if not any(y in (0, HEIGHT - 1) or a == 0 or b == WIDTH - 1 for y, a, b in hole):
                owner[hole[0][:2]].holes += 1
    return sorted(things, key=lambda t: -t.area)
