"""The biscuits of one shift: their shapes, their crumbs and their nodes for Webots. You do not need to change this file.

SHIFT is the number of the shift. The same number always gives the same 60 places on the belt, in the same order:
38 single good biscuits, 4 pairs of good biscuits that stick together, 6 burnt ones, 6 broken ones, and 6 with a bite.
"""
from math import cos, pi, sin
from random import Random

RADIUS = 30.0                                                     # mm: a biscuit is 60 mm wide on average
THICK = 8.0                                                       # mm
KINDS = {"good": 38, "pair": 4, "burnt": 6, "broken": 6, "bite": 6}
POINTS = 72                                                       # corners of an outline


def outline(kind, r, dice):
    """Corners of one biscuit in mm, counter-clockwise. The middle of the round shape is at (0, 0)."""
    waves = [(dice.uniform(0.0, 0.35), dice.uniform(0, 2 * pi), n) for n in (2, 3, 5)]           # no real biscuit is a perfect circle
    where, corners = dice.uniform(0, 2 * pi), []
    deep = dice.uniform(0.05, 0.55) * r                           # broken: distance of the straight break from the middle
    mouth, far = dice.uniform(8.5, 12.0), r + dice.uniform(0.5, 3.0)                             # bite: a round mouth at the edge
    for i in range(POINTS):
        a = 2 * pi * i / POINTS
        d = r + sum(h * cos(n * a + shift) for h, shift, n in waves)
        ahead, side = cos(a - where), far * sin(a - where)
        if kind == "broken" and d * ahead > deep:
            d = deep / ahead + dice.uniform(-0.5, 0.5)
        if kind == "bite" and ahead > 0 and abs(side) < mouth:
            d = min(d, far * ahead - (mouth * mouth - side * side) ** 0.5)
        corners.append((d * cos(a), d * sin(a)))
    return corners


def surface(corners):
    """Area inside an outline in mm2."""
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(corners, corners[1:] + corners[:1])) / 2


def shift(number):
    """The 60 places of a shift. Each place: kind, and a list of pieces (outline, x, y, angle, colour), seen from above. Lengths in mm, angles in radians, colour 1 = normal, 0.3 = burnt."""
    dice = Random(f"shift {number}")
    kinds = [k for k, n in KINDS.items() for _ in range(n)]
    dice.shuffle(kinds)
    places = []
    for kind in kinds:
        x, y, turn = dice.uniform(-8, 8), dice.uniform(-8, 8), dice.uniform(0, 2 * pi)
        bake = dice.gauss(1.0, 0.05)                              # how light or dark it came out of the oven
        bake = max(0.88, min(1.12, bake))
        if kind == "burnt":
            bake = dice.uniform(0.30, 0.42)
        pieces, r = [], dice.gauss(RADIUS, 0.45)
        if kind == "pair":                                        # two biscuits that grew together in the oven
            r2 = dice.gauss(RADIUS, 0.45)
            half = (r + r2 - 1.5) / 2
            for sign, radius in ((-1, r), (1, r2)):
                pieces.append((outline("good", radius, dice), x + sign * half * cos(turn), y + sign * half * sin(turn), dice.uniform(0, 2 * pi), bake))
        else:
            pieces.append((outline(kind, r, dice), x, y, dice.uniform(0, 2 * pi), bake))
        crumbs = []
        for _ in range(dice.choice((0, 0, 1, 2, 3, 5))):          # crumbs lie beside the biscuit
            size, away, a = dice.uniform(1.2, 4.2), dice.uniform(38, 60), dice.uniform(0, 2 * pi)
            cx, cy = x + away * cos(a), y + away * sin(a)
            if abs(cy) < 68 and all((cx - px) ** 2 + (cy - py) ** 2 > (RADIUS + size + 5) ** 2 for _, px, py, _, _ in pieces):
                n = dice.randint(5, 7)
                shape = [(size * dice.uniform(0.7, 1.2) * cos(2 * pi * i / n), size * dice.uniform(0.7, 1.2) * sin(2 * pi * i / n)) for i in range(n)]
                crumbs.append((shape, cx, cy, 0.0, dice.uniform(0.75, 1.0)))
        places.append({"kind": kind, "good": kind in ("good", "pair"), "count": len(pieces), "pieces": pieces, "crumbs": crumbs,
                       "area": sum(surface(p[0]) for p in pieces)})
    return places


def shape(corners, thick, bake, face):
    """One Shape node: a flat body with this outline. The picture of the biscuit lies on top of it."""
    n, m = len(corners), 1000.0
    points = ["0 0 %.5f" % (thick / m)] + ["%.5f %.5f %.5f" % (x / m, y / m, thick / m) for x, y in corners] + ["%.5f %.5f 0" % (x / m, y / m) for x, y in corners]
    faces, marks = [], []
    for i in range(n):
        j = (i + 1) % n
        faces.append("0 %d %d -1" % (1 + i, 1 + j))
        marks.append("0 %d %d -1" % (1 + i, 1 + j))
        faces.append("%d %d %d %d -1" % (1 + i, 1 + n + i, 1 + n + j, 1 + j))
        marks.append("%d %d %d %d -1" % (1 + i, 1 + i, 1 + j, 1 + j))
    places = ["0.5 0.5"] + ["%.4f %.4f" % (0.5 + x / 64, 0.5 + y / 64) for x, y in corners]    # the picture shows 64 mm x 64 mm
    red, rest = 0.88 * bake, 0.88 * bake * (1.0 if bake > 0.6 else 0.94)                        # burnt is a little redder than only dark
    skin = 'baseColorMap ImageTexture { url [ "textures/biscuit%s.png" ] }' % ("" if face else "_plain")
    return ("Shape { appearance PBRAppearance { baseColor %.3f %.3f %.3f roughness 0.95 metalness 0 %s } "
            "geometry IndexedFaceSet { coord Coordinate { point [ %s ] } texCoord TextureCoordinate { point [ %s ] } coordIndex [ %s ] texCoordIndex [ %s ] creaseAngle 0.5 } }"
            % (red, rest, rest, skin, ", ".join(points), ", ".join(places), " ".join(faces), " ".join(marks)))


def nodes(place, name):
    """The nodes of one place: the biscuit (it can be moved), and its crumbs (they stay on the belt)."""
    def pose(piece, thick, face):
        corners, x, y, turn, bake = piece
        return "Pose { translation %.5f %.5f 0 rotation 0 0 1 %.4f children [ %s ] }" % (x / 1000, y / 1000, turn, shape(corners, thick, bake, face))
    body = "DEF %s Pose { translation 0 0 -5 children [ %s ] }" % (name, " ".join(pose(p, THICK, True) for p in place["pieces"]))
    crumbs = "DEF %s_CRUMBS Pose { translation 0 0 -5 children [ %s ] }" % (name, " ".join(pose(c, 2.5, False) for c in place["crumbs"]))
    return body, crumbs
