import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_part1_make_webots_world import A, sh, bx, cy, sp, cn, cap, solid, vp, W, TEAL, VIO, ORA, AMB, DARK, GRN
import math

O = []
H = 0.55
C1 = (0.86, 0.89, 0.91)
k = 0


def wall(a, b, h=H, c=C1):
    global k
    k += 1
    (x0, y0), (x1, y1) = a, b
    t = 0.10
    w, d = abs(x1 - x0) + (t if y0 == y1 else 0), abs(y1 - y0) + (t if x0 == x1 else 0)
    O.append(solid(f'wall {k}', (x0 + x1) / 2, (y0 + y1) / 2, [sh(bx(max(w, t), max(d, t), h), c, (0, 0, h / 2))]))


S = 0.28
e = 0.05
wall((-e, -e), (5 + e, -e), S)
wall((-e, -e), (-e, 4 + e))
wall((-e, 4 + e), (5 + e, 4 + e))
wall((5 + e, -e), (5 + e, 1.2 - e), S)
wall((5 + e, 2.8 + e), (5 + e, 4 + e))
wall((5 + e, 1.2 - e), (17 - e, 1.2 - e), S, (0.75, 0.80, 0.84))
wall((5 + e, 2.8 + e), (17 - e, 2.8 + e), H, (0.75, 0.80, 0.84))
wall((17 - e, -e), (17 - e, 1.2 - e), S)
wall((17 - e, 2.8 + e), (17 - e, 4 + e))
wall((17 - e, -e), (22 + e, -e), S)
wall((17 - e, 4 + e), (22 + e, 4 + e))
wall((22 + e, -e), (22 + e, 4 + e))
O.append(
    solid(
        'floor',
        0,
        0,
        [
            sh(bx(5.1, 4.1, 0.02), (0.55, 0.52, 0.47), (2.5, 2, -0.01), r=0.5),
            sh(bx(12.1, 1.7, 0.02), (0.45, 0.49, 0.52), (11, 2, -0.01), r=0.5),
            sh(bx(5.1, 4.1, 0.02), (0.55, 0.52, 0.47), (19.5, 2, -0.01), r=0.5),
        ]
        + [sh(bx(0.5, 0.05, 0.004), (0.80, 0.82, 0.83), (5.6 + 1.2 * i, 2, 0.002)) for i in range(10)],
    )
)
O += [
    solid(
        'sofa',
        0.45,
        1.4,
        [
            sh(bx(0.7, 1.6, 0.24), TEAL, (0, 0, 0.12)),
            sh(bx(0.18, 1.6, 0.5), TEAL, (-0.26, 0, 0.25)),
            sh(bx(0.5, 0.7, 0.08), (0.07, 0.62, 0.64), (0.08, 0.38, 0.28)),
            sh(bx(0.5, 0.7, 0.08), (0.07, 0.62, 0.64), (0.08, -0.38, 0.28)),
        ],
    ),
    solid(
        'plant pot',
        3.9,
        0.6,
        [sh(cy(0.28, 0.34), ORA, (0, 0, 0.17))]
        + [cap((0, 0, 0.34), (0.24 * math.cos(a), 0.24 * math.sin(a), 0.72), 0.05, (0.2, 0.6, 0.36)) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25)]
        + [cap((0, 0, 0.34), (0, 0, 0.85), 0.05, (0.2, 0.6, 0.36))],
    ),
    solid('box of tools', 2.3, 0.5, [sh(bx(1.1, 0.6, 0.32), AMB, (0, 0, 0.16)), sh(bx(1.0, 0.08, 0.03), DARK, (0, 0, 0.335))], 0.25),
    solid(
        'shelf',
        4.3,
        3.6,
        [
            sh(bx(0.8, 0.5, 0.7), (0.45, 0.35, 0.27), (0, 0, 0.35)),
            sh(bx(0.7, 0.02, 0.12), ORA, (0, -0.255, 0.52)),
            sh(bx(0.7, 0.02, 0.12), VIO, (0, -0.255, 0.32)),
        ],
    ),
    solid(
        'counter',
        18.6,
        3.55,
        [
            sh(bx(1.4, 0.5, 0.46), W, (0, 0, 0.23)),
            sh(bx(1.5, 0.56, 0.05), (0.62, 0.42, 0.25), (0, 0, 0.48)),
            sh(cy(0.06, 0.14), VIO, (0.4, 0, 0.57)),
            sh(cy(0.06, 0.14), ORA, (0.2, 0.05, 0.57)),
        ],
    ),
    solid('column', 21.2, 0.7, [sh(cy(0.35, 0.75), (0.93, 0.90, 0.84), (0, 0, 0.375)), sh(cy(0.40, 0.08), (0.80, 0.76, 0.70), (0, 0, 0.04))]),
    solid('crate', 18.3, 0.45, [sh(bx(1.0, 0.5, 0.36), (0.62, 0.42, 0.25), (0, 0, 0.18)), sh(bx(1.02, 0.06, 0.38), (0.45, 0.30, 0.18), (0, 0.0, 0.18))]),
    solid(
        'machine',
        21.6,
        3.2,
        [
            sh(bx(0.5, 1.0, 0.72), VIO, (0, 0, 0.36)),
            sh(bx(0.02, 0.5, 0.26), (0.75, 0.92, 0.94), (-0.255, 0, 0.5), e=(0.15, 0.3, 0.3)),
            sh(bx(0.02, 0.3, 0.10), DARK, (-0.255, 0, 0.2)),
        ],
    ),
]
P = [(6.9, 1.29), (8.6, 2.71), (10.9, 1.29), (12.4, 2.71), (15.0, 1.29)]
O += [
    solid(f'pillar {i}', x, -40, [sh(bx(0.25, 0.18, 0.58), ORA, (0, 0, 0.29))], 0, f'DEF PILLAR{i} ')  # far away. The program puts them at their places
    for i, (x, _) in enumerate(P)
]
cart = '''DEF CART Robot {
  translation 1.2 2.9 0
  name "cart"
  controller "laser_odometry"
  window "course_panel"
  supervisor TRUE
  children [
    %s
    Lidar { translation 0 0 0.22 name "laser" horizontalResolution 240 fieldOfView 6.28318 verticalFieldOfView 0.02 numberOfLayers 1 near 0.05 minRange 0.2 maxRange 5
      children [ %s ] }
    Display { name "board" width 940 height 330 }
  ]
}''' % (
    '\n    '.join(
        [
            sh(bx(0.38, 0.28, 0.09), (0.93, 0.95, 0.96), (0, 0, 0.12)),
            sh(bx(0.30, 0.20, 0.02), DARK, (0, 0, 0.175)),
            sh(bx(0.03, 0.16, 0.03), AMB, (0.195, 0, 0.12), e=(0.9, 0.6, 0.2)),
        ]
        + [sh(cy(0.055, 0.04), DARK, (x, y, 0.055), (1, 0, 0, 1.5708)) for x in (-0.12, 0.12) for y in (-0.15, 0.15)]
    ),
    sh(cy(0.05, 0.06), TEAL, (0, 0, 0)),
)
v = vp((11.0, -18.2, 17.6), (11.0, 5.9, 0), 0.80)
w = (
    '#VRML_SIM R2027a utf8\n\nWorldInfo {\n  info [\n    "Introduction to Robotics, lecture C4 part 2: laser odometry in a long corridor"\n    "A cart without wheel sensors compares laser scans to find out how far it went."\n  ]\n  title "C4 part 2 - The long corridor"\n  basicTimeStep 40\n  coordinateSystem "ENU"\n}\nViewpoint {\n  %s\n}\nBackground { skyColor [ 0.80 0.86 0.90 ] luminosity 0.6 }\nDirectionalLight { ambientIntensity 0.6 direction 0.35 0.5 -1 intensity 1.7 castShadows TRUE }\n%s\n%s\n'
    % (v.replace(';', '\n  '), '\n'.join(O), cart)
)
open((ROOT + '/webots_exercises/C4_2_long_corridor/worlds/long_corridor.wbt'), 'w').write(w)
print(len(w))
