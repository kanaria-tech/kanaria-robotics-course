import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet'))
from webots_viewpoint import vp
import tools as T


def app(c, r=0.8):
    return f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness 0 }}'


def sh(g, c, t=(0, 0, 0), r=0.8):
    return f'Pose {{ translation {t[0]} {t[1]} {t[2]} children [ Shape {{ {app(c,r)} geometry {g} }} ] }}'


box = lambda *s: 'Box { size %g %g %g }' % s
C = 0.5
o = [
    '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E1 part 2: many robots in one hall"
    "A fleet manager gives jobs and ways to the robots of a small warehouse."
  ]
  title "E1 part 2 - A small warehouse"
  basicTimeStep 40
  coordinateSystem "ENU"
}
Viewpoint {
  '''
    + vp((2.15, -4.9, 9.4), (2.15, 2.55, 0), 0.92).replace(';', '\n  ')
    + '''
}
Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.55 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
]


def solid(n, ch, t=(0, 0, 0), d=''):
    o.append(
        (f'DEF {d} ' if d else '')
        + f'Solid {{\n  translation {t[0]:g} {t[1]:g} {t[2]:g}\n  children [\n    '
        + '\n    '.join(ch)
        + f'\n  ]\n  name "{n}"\n}}\n'
    )


solid('floor', [sh(box(9.0, 7.6, 0.02), '0.42 0.47 0.52', (3.1, 3, -0.011), 0.9)])
road = []
for y in T.ROWS:
    road.append(sh(box(6.5, 0.46, 0.004), '0.60 0.65 0.69', (3.5, y * C, 0), 0.9))
for x in T.AISLES + (1,):
    road.append(sh(box(0.46, 5.46, 0.0045), '0.60 0.65 0.69', (x * C, 3, 0), 0.9))
solid('road', road)
solid('parking', [sh(box(0.42, 0.42, 0.004), '0.36 0.40 0.45', (x * C, y * C, 0), 0.9) for x, y in T.HOMES])
leg = '0.35 0.39 0.44'
for k, xs in enumerate(((2, 3), (5, 6), (8, 9), (11, 12))):
    for m, ys in enumerate(((2, 3, 4, 5), (7, 8, 9, 10))):
        ch = []
        for x in xs:
            for y in ys:
                X, Y = x * C, y * C
                ch.append(sh(box(0.47, 0.47, 0.02), '0.36 0.55 0.78', (X, Y, 0.32), 0.6))
                for a in (-1, 1):
                    for b in (-1, 1):
                        ch.append(sh(box(0.025, 0.025, 0.31), leg, (X + a * 0.215, Y + b * 0.215, 0.155)))
        solid(f'shelves {k}{m}', ch)
for i, (x, y) in enumerate(T.STATIONS):
    solid(
        f'packing table {i}',
        [
            sh(box(0.5, 0.8, 0.04), '0.87 0.72 0.50', (-0.62, y * C, 0.36), 0.6),
            sh(box(0.4, 0.06, 0.34), leg, (-0.62, y * C - 0.3, 0.17)),
            sh(box(0.4, 0.06, 0.34), leg, (-0.62, y * C + 0.3, 0.17)),
            sh(box(0.44, 0.44, 0.004), '0.95 0.70 0.30', (0, y * C, 0), 0.9),
        ],
    )
for i in range(24):
    solid(
        f'robot {i}',
        [sh(box(0.38, 0.34, 0.12), '0.90 0.92 0.94', (0, 0, 0.10), 0.5), sh(box(0.30, 0.26, 0.03), '0.04 0.54 0.56', (0, 0, 0.175), 0.45)]
        + [
            sh('Cylinder { radius 0.04 height 0.36 }', '0.13 0.17 0.21', (0, 0, 0.04)).replace(
                'Pose { translation 0 0 0.04', 'Pose { translation 0 0 0.04 rotation 1 0 0 1.5708'
            )
        ],
        (i, 0, -3),
        f'R{i}',
    )
for i in range(36):
    solid(f'crate {i}', [sh(box(0.27, 0.27, 0.17), '0.93 0.52 0.20', r=0.7), sh(box(0.05, 0.275, 0.172), '0.98 0.86 0.62', r=0.7)], (i, 0, -4), f'B{i}')
o.append('''Robot {
  children [ Display { name "board" width 318 height 398 } ]
  name "fleet manager"
  controller "fleet"
  supervisor TRUE
  window "course_panel"
}
''')
open((ROOT + '/webots_exercises/E1_2_small_warehouse/worlds/small_warehouse.wbt'), 'w').write('\n'.join(o))
