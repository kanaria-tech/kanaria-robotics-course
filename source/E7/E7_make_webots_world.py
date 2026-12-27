"""Writes the world of the exercise E7_help_at_the_elbow: twelve people at their tables, each with a sleeve that can sit on either arm.

    .venv/bin/python E7/E7_make_webots_world.py

Everything is made of simple shapes. The program of the exercise shows the sleeve on the right arm, moves the boxes (they are pictures;
their weight is put into the forearm) and moves the camera if there is more than one person."""
from math import atan2, cos, pi, radians, sin
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / 'webots_exercises' / 'E7_help_at_the_elbow' / 'worlds' / 'help_at_the_elbow.wbt'
LOW, STOP = radians(35), radians(145)
ELBOW, SIDE = 1.08, 0.24
SKIN = [(0.93, 0.76, 0.63), (0.80, 0.60, 0.45), (0.55, 0.38, 0.27), (0.87, 0.69, 0.54)]
SHIRT = [(0.10, 0.50, 0.53), (0.36, 0.32, 0.70), (0.25, 0.45, 0.70), (0.55, 0.60, 0.64), (0.20, 0.55, 0.38), (0.62, 0.42, 0.55)]
HAIR = [(0.16, 0.11, 0.08), (0.45, 0.44, 0.43), (0.33, 0.20, 0.11), (0.09, 0.09, 0.10)]


def look(at, frm, up=(0, 0, 1)):
    """axis and angle of a camera at frm that looks at a point"""
    f = np.array(at, float) - frm
    f /= np.linalg.norm(f)
    left = np.cross(up, f)
    left /= np.linalg.norm(left)
    R = np.stack([f, left, np.cross(f, left)], 1)
    a = np.arccos((np.trace(R) - 1) / 2)
    k = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * np.sin(a))
    return ' '.join(f'{v:.4f}' for v in (*k, a))


def paint(c, rough=0.7):
    return f'appearance PBRAppearance {{ baseColor {c[0]:.2f} {c[1]:.2f} {c[2]:.2f} roughness {rough} metalness 0 }}'


def shape(c, geo, rough=0.7, shadows=True):
    return f'Shape {{ {paint(c, rough)} geometry {geo} {"" if shadows else "castShadows FALSE "}}}'


def pose(t, child, rot=None, name='', kind='Pose', extra=''):
    r = f'rotation {rot} ' if rot else ''
    return f'{name}{kind} {{ translation {t[0]:.4f} {t[1]:.4f} {t[2]:.4f} {r}{extra}children [ {child} ] }}\n'


def limb(a, b, r, c):
    """a capsule between two points"""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    n = np.linalg.norm(d)
    d = d / n
    k, ang = np.array([-d[1], d[0], 0]), np.arccos(np.clip(d[2], -1, 1))
    rot = None if np.linalg.norm(k) < 1e-6 else ' '.join(f'{v:.4f}' for v in (*(k / np.linalg.norm(k)), ang))
    return pose((a + b) / 2, shape(c, f'Capsule {{ height {n:.3f} radius {r} subdivision 20 }}'), rot)


ORANGE, DARK, AMBER = (0.89, 0.34, 0.18), (0.13, 0.19, 0.24), (0.95, 0.66, 0.23)
TURN = '1 0 0 1.5708'  # a cylinder that lies along y


def one(n, x, y, yaw):
    skin, shirt, hair = SKIN[n % 4], SHIRT[n % 6], HAIR[(n * 3) % 4]
    trousers = (0.17, 0.20, 0.27)
    s = ''
    for k in (-1, 1):
        s += limb((0, 0.09 * k, 0.88), (0, 0.10 * k, 0.10), 0.068, trousers)
        s += pose((0.05, 0.10 * k, 0.04), shape((0.08, 0.09, 0.11), 'Box { size 0.25 0.09 0.08 }'))
        s += limb((0, 0.20 * k, 1.37), (0, SIDE * k, ELBOW + 0.02), 0.048, shirt)
    s += pose((0, 0, 1.15), shape(shirt, 'Capsule { height 0.36 radius 0.17 subdivision 28 }'), kind='Transform', extra='scale 0.72 1 1 ')
    s += limb((0, 0, 1.44), (0.01, 0, 1.54), 0.05, skin)
    s += pose((0.02, 0, 1.63), shape(skin, 'Sphere { radius 0.105 subdivision 4 }'), kind='Transform', extra='scale 0.95 0.88 1.1 ')
    s += pose((-0.012, 0, 1.655), shape(hair, 'Sphere { radius 0.112 subdivision 4 }', 0.9), kind='Transform', extra='scale 0.95 0.92 1.02 ')
    # table and shelves
    wood, leg = (0.80, 0.74, 0.65), (0.50, 0.55, 0.60)
    s += pose((0.36, 0, 0.60), shape(wood, 'Box { size 0.40 1.30 0.03 }'))
    for a in (-1, 1):
        s += pose((0.36, 0.60 * a, 0.29), shape(leg, 'Box { size 0.05 0.05 0.58 }'))
        s += pose((0.33, 0.52 * a, 1.012), shape(wood, 'Box { size 0.26 0.24 0.02 }'))
        s += pose((0.44, 0.60 * a, 0.81), shape(leg, 'Box { size 0.025 0.025 0.40 }'))
        s += pose((0.23, SIDE * a - 0.0, 0.6155), shape((0.18, 0.62, 0.36), 'Box { size 0.17 0.17 0.002 }', shadows=False))
    for name, k in (('L', 1), ('R', -1)):
        q = f'{n + 1}{name}'
        e = (0, SIDE * k, ELBOW)
        crate = shape(AMBER, 'Box { size 0.13 0.13 0.13 }') + pose((0, 0, 0.077), shape(DARK, 'Box { size 0.02 0.09 0.025 }'))
        low, high = (0.33 * sin(LOW), SIDE * k, ELBOW - 0.33 * cos(LOW) - 0.125), (0.31, 0.52 * k, 1.088)
        s += pose(low, crate, name=f'DEF HAND{q} ') + pose(low, crate, name=f'DEF TABLE{q} ') + pose(high, crate, name=f'DEF SHELF{q} ')
        # the upper half of the sleeve: motor beside the elbow, plate and cuff on the upper arm
        out = 0.066 * k
        upper = pose((0, out, 0), shape(ORANGE, 'Cylinder { height 0.035 radius 0.045 }'), TURN)
        upper += pose((0, out + 0.019 * k, 0), shape(DARK, 'Cylinder { height 0.006 radius 0.022 }'), TURN)
        upper += pose((0, out, 0.10), shape(ORANGE, 'Box { size 0.03 0.012 0.20 }'))
        upper += pose((0, -0.018 * k, 0.17), shape(DARK, 'Cylinder { height 0.055 radius 0.062 }'))
        s += pose(e, upper, name=f'DEF UPPER{q} ', kind='Transform', extra='scale 1 1 1 ')
        lower = pose((0, out - 0.012 * k, -0.11), shape(ORANGE, 'Box { size 0.03 0.012 0.22 }'))
        lower += pose((0, 0, -0.20), shape(DARK, 'Cylinder { height 0.055 radius 0.052 }'))
        arm = limb((0, 0, 0), (0, 0, -0.24), 0.040, skin) + pose((0, 0, -0.32), shape(skin, 'Sphere { radius 0.05 subdivision 3 }'), kind='Transform', extra='scale 0.9 0.8 1.15 ')
        arm += pose((0, 0, 0), lower, name=f'DEF LOWER{q} ', kind='Transform', extra='scale 1 1 1 ')
        s += f'''DEF JOINT{q} HingeJoint {{
  jointParameters HingeJointParameters {{ axis 0 -1 0 anchor {e[0]} {e[1]} {e[2]} position {LOW:.6f} minStop {LOW - 1e-6:.6f} maxStop {STOP:.6f} dampingConstant 0.15 }}
  device [ RotationalMotor {{ name "elbow {q}" maxTorque 200 maxVelocity 100 }} PositionSensor {{ name "angle {q}" }} ]
  endPoint Solid {{
    translation {e[0]} {e[1]} {e[2]} rotation 0 -1 0 {LOW:.6f}
    children [ {arm} ]
    name "forearm {q}"
    physics DEF MASS{q} Physics {{ density -1 mass 1.5 centerOfMass [ 0 0 -0.16 ] inertiaMatrix [ 0.02 0.02 0.002, 0 0 0 ] }}
  }}
}}
'''
    return pose((x, y, 0), s, f'0 0 1 {yaw}')


PLACES = [(0, 0)] + [(1.75 * k, 2.9) for k in (-2, -1, 0, 1, 2)] + [(1.75 * k, 5.1) for k in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5)]
people = ''.join(one(n, x, y, -pi / 2 + (0.30 if n else 0.75)) for n, (x, y) in enumerate(PLACES))
eye, at = (0.10, -2.75, 1.95), (0.16, 0, 1.13)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture E7: help at the elbow"
    "People lift boxes with both arms. One arm wears a sleeve with a motor. The people are simple models, see controllers/sleeve/people.py."
    "This world was written by source/E7/E7_make_webots_world.py."
  ]
  title "E7 - Help at the elbow"
  basicTimeStep 4
  coordinateSystem "ENU"
}}
DEF VIEW Viewpoint {{
  fieldOfView 0.85
  orientation {look(at, eye)}
  position {eye[0]} {eye[1]} {eye[2]}
}}
Background {{ skyColor [ 0.86 0.9 0.93 ] luminosity 0.7 }}
DirectionalLight {{ ambientIntensity 0.4 direction 0.35 0.75 -1 intensity 1.7 castShadows TRUE }}
DEF FLOOR Solid {{
  translation 0 3 -0.01
  children [ {shape((0.62, 0.67, 0.70), 'Box { size 16 13 0.02 }', 0.95)} ]
  name "floor"
}}
DEF PEOPLE Robot {{
  children [
{people}  ]
  name "twelve people"
  controller "sleeve"
  supervisor TRUE
  window "course_panel"
}}
''', encoding='utf-8')
print(OUT, 'hall view:', look((0.0, 2.75, 0.75), (-2.2, -6.0, 5.2)))
