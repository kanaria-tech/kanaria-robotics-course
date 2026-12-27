import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math, sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/webots_exercises/C4_1_museum_at_night/controllers/night_guard')]
import tools as t
from webots_viewpoint import vp

A = lambda c, r=0.6, m=0, e=None: 'appearance PBRAppearance { baseColor %s roughness %s metalness %s%s }' % (
    ' '.join(f'{x:.3g}' for x in c),
    r,
    m,
    (' emissiveColor ' + ' '.join(f'{x:.3g}' for x in e)) if e else '',
)


def sh(g, c, p=(0, 0, 0), rot=None, **k):
    return 'Pose { translation %.4g %.4g %.4g%s children [ Shape { %s geometry %s } ] }' % (
        *p,
        ' rotation %s' % ' '.join(f'{v:.5g}' for v in rot) if rot else '',
        A(c, **k),
        g,
    )


bx = lambda x, y, z: f'Box {{ size {x:.4g} {y:.4g} {z:.4g} }}'
cy = lambda r, h: f'Cylinder {{ radius {r:.4g} height {h:.4g} subdivision 32 }}'
sp = lambda r: f'Sphere {{ radius {r:.4g} subdivision 4 }}'
cn = lambda r, h: f'Cone {{ bottomRadius {r:.4g} height {h:.4g} subdivision 32 }}'


def cap(p, q, r, c):
    d = [b - a for a, b in zip(p, q)]
    L = math.dist(p, q)
    z = [v / L for v in d]
    ax = (-z[1], z[0], 0)
    n = math.hypot(ax[0], ax[1])
    an = math.atan2(n, z[2])
    rot = (ax[0] / n, ax[1] / n, 0, an) if n > 1e-6 else None
    return sh(f'Capsule {{ radius {r:.4g} height {L:.4g} }}', c, [(a + b) / 2 for a, b in zip(p, q)], rot)


def solid(name, x, y, ch, a=0, d=''):
    return '%sSolid { translation %.4g %.4g 0 rotation 0 0 1 %.4g name "%s" children [ %s ] }' % (d, x, y, a, name, ' '.join(ch))


W = (0.93, 0.94, 0.95)
TEAL = (0.04, 0.54, 0.56)
VIO = (0.36, 0.32, 0.72)
ORA = (0.89, 0.34, 0.18)
AMB = (0.95, 0.66, 0.23)
DARK = (0.09, 0.13, 0.17)
GRN = (0.18, 0.55, 0.38)
H = 0.62
O = []
wall = lambda n, x, y, w, h, c=W, hh=H: O.append(solid(n, x, y, [sh(bx(w, h, hh), c, (0, 0, hh / 2))]))
wall('wall s', 4, -0.04, 8.16, 0.08, hh=0.34)
wall('wall n', 4, 6.04, 8.16, 0.08)
wall('wall w', -0.04, 3, 0.08, 6)
wall('wall e', 8.04, 3, 0.08, 6)
wall('centre', 4, 3, 3.2, 1.6, (0.80, 0.84, 0.87))
k = 0
for x in (2.4, 5.6):
    for y, h in ((0.2, 0.4), (2.0, 0.4), (4.0, 0.4), (5.8, 0.4)):
        k += 1
        wall(f'door {k}', x, y, 0.1, h, (0.80, 0.84, 0.87), hh=0.62 if y > 0.5 else 0.34)
f = [sh(bx(8, 6, 0.02), (0.42, 0.38, 0.33), (4, 3, -0.01), r=0.35)] + [
    sh(bx(0.98, 0.98, 0.004), (0.50, 0.455, 0.40), (i + 0.5, j + 0.5, 0.001), r=0.35) for i in range(8) for j in range(6) if (i + j) % 2
]
O.append(solid('floor', 0, 0, f))
P = [(x, 5.985, 0.40, 0) for x in (1.3, 3.1, 5.0, 6.6)] + [(x, 2.19, 0.36, 0) for x in (3.1, 4.0, 4.9)]
col = [ORA, TEAL, VIO, AMB, GRN]
for i, (x, y, z, _) in enumerate(P):
    O.append(
        solid(
            f'picture {i}',
            x,
            y,
            [
                sh(bx(0.56, 0.02, 0.36), DARK, (0, 0, z)),
                sh(bx(0.48, 0.024, 0.28), col[i % 5], (0, -0.002, z)),
                sh(bx(0.2, 0.03, 0.14), col[(i + 2) % 5], (-0.08, -0.002, z + 0.03)),
                sh(bx(0.12, 0.034, 0.2), (0.95, 0.95, 0.9), (0.1, -0.002, z - 0.02)),
            ],
        )
    )
O.append(
    solid(
        'globe',
        0.7,
        0.7,
        [sh(cy(0.35, 0.30), (0.20, 0.25, 0.31), (0, 0, 0.15)), sh(sp(0.33), (0.14, 0.42, 0.72), (0, 0, 0.58), r=0.3)]
        + [
            sh(sp(q), (0.25, 0.62, 0.35), (0.2 * math.cos(a) * math.cos(e), 0.2 * math.sin(a) * math.cos(e), 0.58 + 0.2 * math.sin(e)))
            for a, e, q in ((0.8, 0.3, 0.16), (2.4, -0.2, 0.15), (4.0, 0.5, 0.15), (5.3, -0.4, 0.155), (1.4, 1.1, 0.15))
        ],
    )
)
O.append(
    solid(
        'vase',
        4,
        0.3,
        [
            sh(cy(0.20, 0.30), W, (0, 0, 0.15)),
            sh(sp(0.15), ORA, (0, 0, 0.43), r=0.25),
            sh(cy(0.06, 0.16), ORA, (0, 0, 0.60), r=0.25),
            sh(cy(0.10, 0.02), ORA, (0, 0, 0.68), r=0.25),
        ],
    )
)
O.append(
    solid(
        'pyramid',
        7.2,
        1.0,
        [
            sh(
                bx(0.9 * (1 - k / 6) if k else 0.9, 0.9 * (1 - k / 6) if k else 0.9, 0.11 if k else 0.24),
                (0.86, 0.70, 0.42) if k % 2 else (0.78, 0.61, 0.34),
                (0, 0, 0.12 if not k else 0.24 + 0.11 * (k - 0.5)),
            )
            for k in range(6)
        ],
        0.5,
    )
)
O.append(
    solid(
        'rocket',
        7.35,
        5.2,
        [
            sh(cy(0.30, 0.24), (0.20, 0.25, 0.31), (0, 0, 0.12)),
            sh(cy(0.17, 0.62), W, (0, 0, 0.60), r=0.3),
            sh(cn(0.17, 0.30), ORA, (0, 0, 1.06), r=0.3),
            sh(cy(0.06, 0.02), TEAL, (-0.165, 0, 0.72), (0, 1, 0, 1.5708)),
        ]
        + [sh(bx(0.16, 0.02, 0.24), ORA, (0.22 * math.cos(a), 0.22 * math.sin(a), 0.40), (0, 0, 1, a)) for a in (0.5, 2.6, 4.7)],
    )
)
O.append(
    solid(
        'statue',
        4.2,
        5.65,
        [
            sh(bx(0.45, 0.45, 0.34), W, (0, 0, 0.17)),
            cap((-0.05, 0, 0.38), (-0.04, 0, 0.56), 0.04, VIO),
            cap((0.05, 0, 0.38), (0.04, 0, 0.56), 0.04, VIO),
            cap((0, 0, 0.60), (0, 0, 0.78), 0.09, VIO),
            sh(sp(0.075), VIO, (0, 0, 0.97)),
            cap((-0.10, 0, 0.80), (-0.24, 0, 1.02), 0.028, VIO),
            cap((0.10, 0, 0.80), (0.22, 0, 0.64), 0.028, VIO),
        ],
        0.3,
    )
)
d = [sh(bx(0.5, 1.5, 0.24), (0.33, 0.42, 0.36), (0, 0, 0.12))]
q = lambda a, z, c=0: (c, a, 0.24 + z * 0.36)
G_ = GRN
g2 = (0.12, 0.40, 0.27)
d += (
    [cap(q(-0.18, 0.95), q(0.18, 1.0), 0.15, G_)]
    + [
        cap(q(*a), q(*b), r, G_)
        for a, b, r in (
            ((0.25, 1.1), (0.42, 1.6), 0.085),
            ((0.42, 1.6), (0.50, 2.05), 0.06),
            ((0.50, 2.05), (0.53, 2.35), 0.048),
            ((-0.25, 1.0), (-0.45, 0.8), 0.085),
            ((-0.45, 0.8), (-0.62, 0.62), 0.05),
            ((-0.62, 0.62), (-0.70, 0.55), 0.03),
        )
    ]
    + [cap(q(0.52, 2.4), q(0.62, 2.4), 0.052, G_)]
    + [cap(q(a, 0.8, c), q(a, 0.15, c), 0.045, g2) for a in (-0.18, 0.2) for c in (-0.10, 0.10)]
)
O.append(solid('dinosaur', 0.45, 4.2, d))
visitor = solid(
    'visitor',
    4,
    3,
    [cap((0, 0, 0.10), (0, 0, 0.42), 0.17, VIO), sh(sp(0.10), (0.85, 0.65, 0.52), (0, 0, 0.70)), sh(cy(0.16, 0.04), DARK, (0, 0, 0.02))],
    0,
    'DEF VISITOR ',
).replace('translation 4 3 0', 'translation 4 3 -3')
guard = '''DEF GUARD Robot {
  translation 1.6 1.1 0
  name "night guard"
  controller "night_guard"
  supervisor TRUE
  window "course_panel"
  children [
    %s
    Lidar { translation 0 0 0.19 name "laser" horizontalResolution 360 fieldOfView 6.28318 verticalFieldOfView 0.02 numberOfLayers 1 near 0.05 minRange 0.18 maxRange 4
      children [ %s ] }
    Display { name "board" width 600 height 480 }
  ]
}''' % (
    '\n    '.join(
        [
            sh(cy(0.16, 0.10), DARK, (0, 0, 0.08)),
            sh(cy(0.15, 0.03), (0.86, 0.88, 0.90), (0, 0, 0.145)),
            sh(bx(0.05, 0.10, 0.02), AMB, (0.14, 0, 0.12), e=(0.9, 0.6, 0.2)),
            sh(cy(0.035, 0.06), TEAL, (0, 0.17, 0.035), (1, 0, 0, 1.5708)),
            sh(cy(0.035, 0.06), TEAL, (0, -0.17, 0.035), (1, 0, 0, 1.5708)),
        ]
    ),
    sh(cy(0.045, 0.05), ORA, (0, 0, 0)),
)
spot = (
    lambda x, y, i: f'SpotLight {{ location {x} {y} 3.2 direction 0 0 -1 beamWidth 0.25 cutOffAngle 0.5 intensity {i} attenuation 0 0 0.35 color 1 0.93 0.8 castShadows FALSE }}'
)
v = vp((1.05, -7.0, 12.0), (1.05, 2.75, 0), 0.80)
w = (
    '#VRML_SIM R2027a utf8\n\nWorldInfo {\n  info [\n    "Introduction to Robotics, lecture C4 part 1: a map from nothing"\n    "A guard robot drives one round through a museum and draws the map."\n  ]\n  title "C4 part 1 - The museum at night"\n  basicTimeStep 40\n  coordinateSystem "ENU"\n}\nViewpoint {\n  %s\n}\nBackground { skyColor [ 0.075 0.105 0.135 ] luminosity 0.55 }\nDirectionalLight { ambientIntensity 0.75 direction 0.35 0.5 -1 intensity 1.5 color 0.86 0.92 1 castShadows TRUE }\n%s\n%s\n%s\n%s\n'
    % (
        v.replace(';', '\n  '),
        '\n'.join(spot(x, y, i) for x, y, i in ((0.45, 4.2, 3.2), (7.2, 1.0, 3), (7.35, 5.2, 3), (0.7, 0.7, 2.6), (4, 0.35, 2.6), (4.2, 5.6, 2.8))),
        '\n'.join(O),
        visitor,
        guard,
    )
)
if __name__ == '__main__':  # C4_part2_make_webots_world.py imports this file: an import must not write the world of part 1
    open((ROOT + '/webots_exercises/C4_1_museum_at_night/worlds/museum_at_night.wbt'), 'w').write(w)
    print(len(w), 'viewpoint', v)
