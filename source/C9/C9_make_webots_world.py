"""Makes the world of the exercise C9_take_the_gap: a main road, the station road, a small town and 14 cars.
    python3 C9_make_webots_world.py"""
import random
import sys
from math import cos, pi, radians, sin
from pathlib import Path

ROOM = Path(__file__).resolve().parent.parent / "webots_exercises/C9_take_the_gap"
OUT = ROOM / "worlds/take_the_gap.wbt"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOM / "controllers/taxi"))
from traffic import path  # noqa: E402
rng = random.Random(9)


def look(colour, rough=0.8, see_through=0):
    return f"appearance PBRAppearance {{ baseColor {colour} roughness {rough} metalness 0{f' transparency {see_through}' if see_through else ''} }}"


def shape(x, y, z, geometry, colour, rough=0.8, turn=""):
    return f"Pose {{ translation {x:g} {y:g} {z:g} {turn}children [ Shape {{ {look(colour, rough)} geometry {geometry} }} ] }}"


def box(x, y, z, a, b, c, colour, rough=0.8):
    return shape(x, y, z, f"Box {{ size {a:g} {b:g} {c:g} }}", colour, rough)


def car(body, sensor=False):
    """4.5 m long, 1.9 m wide, front to +x, origin in the middle on the ground"""
    parts = [box(0, 0, 0.62, 4.5, 1.9, 0.62, body, 0.35), box(-0.25, 0, 1.18, 2.3, 1.66, 0.52, "0.13 0.19 0.24", 0.2),
             box(-0.25, 0, 1.46, 2.1, 1.6, 0.06, body, 0.35)]
    for x in (1.4, -1.4):
        parts += [shape(x, y, 0.33, "Cylinder { height 0.22 radius 0.33 }", "0.1 0.1 0.11", 0.9, f"rotation 1 0 0 {pi / 2:.4f} ") for y in (0.86, -0.86)]
    for y in (0.65, -0.65):
        parts += [box(2.25, y, 0.7, 0.04, 0.36, 0.16, "1 0.98 0.85", 0.3), box(-2.25, y, 0.7, 0.04, 0.36, 0.16, "0.75 0.1 0.08", 0.3)]
    if sensor:
        parts += [shape(-0.25, 0, 1.62, "Cylinder { height 0.28 radius 0.3 }", "0.05 0.56 0.55", 0.4), box(0, 0, 0.62, 3.6, 1.92, 0.14, "0.91 0.45 0.13", 0.4)]
    return "\n    ".join(parts)


w = ['''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture C9: a taxi without a driver joins the main road"
    "All cars are moved by formulas. Tyres and turning over are not calculated."
  ]
  title "C9 - Take the gap"
  basicTimeStep 50
  coordinateSystem "ENU"
}
Viewpoint {
  fieldOfView 0.9
  orientation -0.156100 0.050349 0.986457 2.525493
  position 26 -34 20
}
Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.9 }
DirectionalLight { ambientIntensity 0.5 direction 0.4 0.6 -1 intensity 1.8 castShadows TRUE }''']
road, line, walk, grass = "0.36 0.39 0.42", "0.95 0.95 0.93", "0.78 0.78 0.76", "0.66 0.75 0.60"
still = [box(0, 0, -0.06, 3000, 3000, 0.1, grass, 1), box(-40, 1.75, -0.02, 640, 7, 0.08, road, 1), box(-9.75, -51.75, -0.021, 7, 100, 0.08, road, 1),
         box(-40, 6.6, 0.02, 640, 2.2, 0.16, walk, 1), box(-186.6, -2.85, 0.02, 346.7, 2.2, 0.16, walk, 1), box(140, -2.85, 0.02, 280, 2.2, 0.16, walk, 1)]
# The corner of the station road is round, with the same middle (0, -8) as our turn. The kerb has a radius of 6.25 m, the inner side of the taxi 7.05 m.
still.append(box(-5.15, -54.875, 0.02, 2.2, 93.75, 0.16, walk, 1))
for d in [93.75 + 7.5 * k for k in range(12)]:          # twelve pieces: the pavement, and the asphalt between its kerb and the two roads
    for r, size, z, colour in ((5.15, "2.2 0.83 0.16", 0.02, walk), (7.55, "2.7 1.17 0.08", -0.022, road)):
        still.append(shape(r * cos(radians(d)), -8 + r * sin(radians(d)), z, f"Box {{ size {size} }}", colour, 1, f"rotation 0 0 1 {radians(d):.4f} "))
still += [box(x, 1.75, 0.025, 3, 0.14, 0.012, line) for x in range(-354, 280, 9)]
still += [box(-8, -2.3, 0.025, 3.2, 0.4, 0.012, line)] + [box(-9.75, y, 0.025, 0.14, 3, 0.012, line) for y in range(-98, -5, 9)]
houses = ["0.86 0.80 0.72", "0.80 0.72 0.66", "0.74 0.78 0.82", "0.88 0.85 0.78", "0.78 0.70 0.72"]
for side, y0 in ((1, 18), (-1, -14)):
    x = -190
    while x < 180:
        a, b, c = rng.uniform(10, 18), rng.uniform(8, 11), rng.choice((6, 9, 12))
        if side == 1:
            still.append(box(x + a / 2, y0 + b / 2, c / 2, a, b, c, rng.choice(houses)))
            still += [box(x + a / 2, y0 - 0.02, z, a * 0.8, 0.05, 1.1, "0.42 0.52 0.60", 0.3) for z in [1.8 + 3 * k for k in range(int(c // 3))]]
        x += a + rng.uniform(3, 7)
for x in range(-180, 180, 15):
    for y in (10.5, -7.5):
        if y > 0 or x < -80 or x > 40:
            still += [shape(x, y, 1.3, "Cylinder { height 2.6 radius 0.16 }", "0.45 0.34 0.25"), shape(x, y, 3.5, "Sphere { radius 1.5 subdivision 3 }", "0.38 0.56 0.36")]
w.append("Solid {\n  children [\n    " + "\n    ".join(still) + '\n  ]\n  name "town"\n}')
w.append(f'''DEF BEAM Pose {{
  translation -60 0 0.03
  children [ Shape {{ {look("0.05 0.56 0.55", 0.6, 0.35)} geometry Box {{ size 120 0.5 0.02 }} castShadows FALSE }} ]
}}''')
paint = ["0.55 0.60 0.66", "0.30 0.42 0.56", "0.72 0.74 0.76", "0.44 0.50 0.46", "0.62 0.52 0.48"]
for k in range(14):
    w.append(f'DEF CAR{k} Solid {{\n  translation 0 0 -20\n  children [\n    {car(paint[k % 5])}\n  ]\n  name "car {k}"\n}}')
x, y, h = path(0.0)                                   # here the first ride begins: already a little turned
w.append(f'''DEF TAXI Robot {{
  translation {x:.3f} {y:.3f} 0
  rotation 0 0 1 {h:.4f}
  supervisor TRUE
  children [
    {car("0.96 0.96 0.95", True)}
  ]
  name "taxi"
  controller "taxi"
  window "course_panel"
}}''')
OUT.write_text("\n".join(w) + "\n", encoding="utf-8")
print(OUT, len(w), "nodes")
