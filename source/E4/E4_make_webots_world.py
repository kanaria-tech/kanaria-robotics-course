import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
from A3_part1_make_webots_world import box
from math import *

OUT = ROOT + '/webots_exercises/E4_one_small_wish/worlds/courier.wbt'


def shp(x, y, z, geo, col, rot='', ro=0.7, tr=0):
    return f'Pose {{ translation {x:.4g} {y:.4g} {z:.5g} {rot} children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness {ro} metalness 0 transparency {tr} }} geometry {geo} }} ] }}\n'


Bx = lambda x, y, z: f'Box {{ size {x:.4g} {y:.4g} {z:.4g} }}'
TEAL = '0.04 0.54 0.56'
ORG = '0.89 0.34 0.18'
DARK = '0.13 0.19 0.24'
VIO = '0.36 0.32 0.72'
AMB = '0.95 0.66 0.23'
WHT = '0.93 0.94 0.95'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E4: one small wish."
    "A courier brings blood samples from the ward to the laboratory. Six budgets decide whether it can."
  ]
  title "E4 - One small wish"
  physicsDisableTime 0
  basicTimeStep 10
  coordinateSystem "ENU"
  contactProperties [
    ContactProperties { material1 "wheel" coulombFriction [ 1.2 ] softCFM 0.0001 }
  ]
}
'''
v = vp([1.3, -6.6, 3.3], [1.3, 0.25, 0.50], 0.78).split(';')
s += 'DEF VIEW Viewpoint {\n  ' + '\n  '.join(v) + '\n  follow "courier 07"\n  followType "Tracking Shot"\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.45 direction 0.35 0.75 -1 intensity 1.6 castShadows TRUE }
'''
X0, X1, L = 8.0, 12.0, 4.0
a = radians(5)
H = (X1 - X0) * tan(a)
D1, D2 = 17.5, 21.5
T = 0.10


def flat(n, x0, x1, z):
    return box(n, round((x0 + x1) / 2, 4), 0, round(z - T / 2, 5), round(x1 - x0, 4), 2.3, T, '0.50 0.55 0.59')


def ramp(n, x0, x1, z0, z1):
    b = -atan2(z1 - z0, x1 - x0)
    l = hypot(x1 - x0, z1 - z0)
    mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
    mx += -T / 2 * sin(-b)
    mz -= T / 2 * cos(b)
    if z1 > z0:
        mx = (x0 + x1) / 2 + T / 2 * sin(-b)
    else:
        mx = (x0 + x1) / 2 + T / 2 * sin(-b)
    return f'DEF {n} Solid {{ translation {mx:.5f} 0 {mz:.5f} rotation 0 1 0 {b:.6f} children [ Shape {{ appearance PBRAppearance {{ baseColor 0.44 0.50 0.55 roughness 0.8 metalness 0 }} geometry DEF {n}_G {Bx(l,2.3,T)} }} ] name "{n.lower()}" boundingObject USE {n}_G }}\n'


s += flat('FLOOR1', -2, X0, 0) + ramp('RAMP_UP', X0, X1, 0, H) + flat('FLOOR2', X1, D1, H) + ramp('RAMP_DOWN', D1, D2, H, 0) + flat('FLOOR3', D2, 34, 0)


def zf(x):
    return 0 if x < X0 else (x - X0) * tan(a) if x < X1 else H if x < D1 else (D2 - x) * tan(a) if x < D2 else 0


# door sills, 10 mm high, flat strips
for i, x in enumerate((4.0, 25.0)):
    s += f'DEF SILL{i+1} Solid {{ translation {x} 0 0.005 children [ Shape {{ appearance PBRAppearance {{ baseColor 0.80 0.82 0.84 roughness 0.4 metalness 0.3 }} geometry DEF SG{i} {Bx(.06,2.3,.010)} }} ] name "door sill {i+1}" boundingObject USE SG{i} }}\n'
g = ''
# far wall in pieces that follow the floor, base board, hand rail, doors, pictures
W = 1.15
edges = [-2] + [2 * i for i in range(0, 17)] + [34]
g += shp(16, W + 0.05, 0.95, Bx(36, 0.10, 1.9), WHT)
g += shp(16, W - 0.005, 0.9, Bx(36, 0.03, 0.10), TEAL)
g += shp(16, W - 0.012, 1.45, Bx(36, 0.02, 0.03), '0.80 0.85 0.88')


def door(x, col):
    z = zf(x)
    return (
        shp(x, W - 0.012, z + 0.78, Bx(0.92, 0.03, 1.56), col)
        + shp(x, W - 0.03, z + 0.78, Bx(0.80, 0.02, 1.46), '0.84 0.88 0.90')
        + shp(x + 0.30, W - 0.05, z + 0.75, 'Sphere { radius 0.03 subdivision 3 }', DARK)
    )


for x, c in ((1.5, TEAL), (6.2, TEAL), (12.45, ORG), (15, TEAL), (23.3, TEAL), (27.4, TEAL)):
    g += door(x, c)
for x in (4.0, 25.0):
    g += shp(x, W - 0.03, 1.0, Bx(0.10, 0.12, 2.0), VIO) + shp(x, -W + 0.03, 0.35, Bx(0.10, 0.10, 0.70), VIO)
import random

R = random.Random(4)
for x in (2.9, 8.6, 10.6, 13.8, 16.6, 19.6, 22.0, 28.9):
    c = [TEAL, AMB, VIO, ORG][R.randrange(4)]
    c2 = [AMB, TEAL, ORG, VIO][R.randrange(4)]
    g += (
        shp(x, W - 0.02, 1.32 + zf(x) * 0.6, Bx(0.62, 0.03, 0.42), '0.30 0.36 0.41')
        + shp(x, W - 0.035, 1.32 + zf(x) * 0.6, Bx(0.56, 0.02, 0.36), '0.97 0.97 0.96')
        + shp(x - 0.1, W - 0.05, 1.30 + zf(x) * 0.6, 'Cylinder { radius 0.10 height 0.01 }', c, 'rotation 1 0 0 1.5708')
        + shp(x + 0.12, W - 0.05, 1.36 + zf(x) * 0.6, Bx(0.16, 0.01, 0.16), c2)
    )
# benches and plants
for x in (0.2, 7.4, 22.6, 24.2):
    g += (
        shp(x, W - 0.17, zf(x) + 0.22, Bx(0.95, 0.30, 0.05), AMB)
        + shp(x - 0.4, W - 0.17, zf(x) + 0.1, Bx(0.04, 0.28, 0.2), DARK)
        + shp(x + 0.4, W - 0.17, zf(x) + 0.1, Bx(0.04, 0.28, 0.2), DARK)
    )
for x in (5.2, 14.0, 26.3):
    g += shp(x, W - 0.18, zf(x) + 0.14, 'Cylinder { radius 0.12 height 0.28 }', ORG)
    for k in range(7):
        b = k * 0.9
        g += shp(x + 0.10 * cos(b), W - 0.18 + 0.10 * sin(b) * 0.6, zf(x) + 0.42 + 0.05 * (k % 3), 'Sphere { radius 0.085 subdivision 2 }', '0.18 0.55 0.34')
# low near edge, lane lines
g += shp(16, -W - 0.02, 0.0, Bx(36, 0.04, 0.10), '0.75 0.79 0.82')
for x0, x1 in ((-2, X0), (X1, D1), (D2, 34)):
    for y in (-0.48, 0.48):
        g += shp((x0 + x1) / 2, y, zf((x0 + x1) / 2) + 0.0015, Bx(x1 - x0, 0.03, 0.003), '0.95 0.80 0.35')
for x0, x1, q in ((X0, X1, -a), (D1, D2, a)):
    for y in (-0.48, 0.48):
        g += shp((x0 + x1) / 2, y, H / 2 + 0.0015, Bx(hypot(x1 - x0, H), 0.03, 0.003), '0.95 0.80 0.35', f'rotation 0 1 0 {q:.6f}')
for i in range(9):
    x = X0 + 0.25 + i * 0.42
    g += shp(x, 0, zf(x) + 0.0015, Bx(0.05, 0.8, 0.003), '0.62 0.67 0.71', f'rotation 0 1 0 {-a:.6f}')
# start and laboratory
g += shp(0, 0, 0.002, Bx(0.80, 0.80, 0.004), '0.55 0.75 0.76')
g += shp(30, 0, 0.002, Bx(0.80, 0.80, 0.004), '0.55 0.75 0.76') + shp(30 + 0.40, 0, 0.004, Bx(0.05, 1.1, 0.004), ORG)
g += shp(30.2, W - 0.25, 0.42, Bx(2.4, 0.48, 0.05), WHT)
for x in (29.1, 31.3):
    g += shp(x, W - 0.25, 0.2, Bx(0.05, 0.44, 0.40), DARK)
for k, (x, c) in enumerate(((29.4, TEAL), (29.62, ORG), (29.84, AMB), (30.06, TEAL), (30.28, VIO))):
    g += shp(x, W - 0.28, 0.56, 'Cylinder { radius 0.035 height 0.22 }', c, '', 0.2, 0.15)
g += shp(30.85, W - 0.25, 0.60, Bx(0.42, 0.34, 0.32), DARK) + shp(30.85, W - 0.43, 0.63, Bx(0.30, 0.01, 0.18), TEAL)
s += g
c = AMB
s += (
    f'''DEF NURSE Solid {{
  translation 12.45 1.25 {H:.4f}
  children [
    '''
    + shp(0, 0, 0.62, 'Cylinder { radius 0.15 height 0.62 }', WHT)
    + shp(0, 0, 1.06, 'Sphere { radius 0.13 subdivision 3 }', c)
    + shp(0, 0.08, 0.16, 'Cylinder { radius 0.06 height 0.32 }', TEAL)
    + shp(0, -0.08, 0.16, 'Cylinder { radius 0.06 height 0.32 }', TEAL)
    + shp(0, 0, 0.66, 'Cylinder { radius 0.153 height 0.10 }', TEAL)
    + shp(-0.13, 0, 1.12, Bx(0.06, 0.14, 0.08), WHT)
    + '''  ]
  name "nurse"
}
'''
)
wh = ''
for i, (x, y) in enumerate(((0.23, 0.25), (0.23, -0.25), (-0.23, 0.25), (-0.23, -0.25))):
    wh += f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor {x} {y} 0 }}
      device [ RotationalMotor {{ name "wheel {i+1}" maxVelocity 40 maxTorque 10 }} PositionSensor {{ name "turn {i+1}" }} ]
      endPoint Solid {{
        translation {x} {y} 0
        rotation 1 0 0 0
        children [ Pose {{ rotation 1 0 0 1.5708 children [ DEF WH{i} Shape {{ appearance PBRAppearance {{ baseColor {DARK} roughness 0.8 metalness 0 }} geometry Cylinder {{ radius 0.1 height 0.045 subdivision 48 }} }} ] }} {shp(0,.025*(1 if y>0 else -1),0,'Cylinder { radius 0.055 height 0.006 }',ORG,'rotation 1 0 0 1.5708').strip()} {shp(.03,.029*(1 if y>0 else -1),0,'Cylinder { radius 0.012 height 0.006 }',WHT,'rotation 1 0 0 1.5708').strip()} ]
        name "wheel {i+1}"
        contactMaterial "wheel"
        boundingObject Pose {{ rotation 1 0 0 1.5708 children [ Cylinder {{ radius 0.1 height 0.045 subdivision 48 }} ] }}
        physics Physics {{ density -1 mass 0.4 }}
      }}
    }}
'''
s += (
    '''Robot {
  translation 0 0 0.1002
  children [
'''
    + wh
    + '    '
    + shp(0, 0, 0.045, Bx(0.66, 0.42, 0.03), DARK)
    + shp(0, 0, 0.38, Bx(0.66, 0.42, 0.02), TEAL)
    + ''.join(shp(x, y, 0.21, Bx(0.025, 0.025, 0.33), '0.60 0.65 0.69') for x in (0.31, -0.31) for y in (0.19, -0.19))
    + f'''    Pose {{ translation -0.13 0 0.112 children [ Shape {{ appearance PBRAppearance {{ baseColor {AMB} roughness 0.5 metalness 0 }} geometry DEF BATTERY_BOX {Bx(.17,.24,.10)} }} ] }}
    Pose {{ translation 0.10 0 0.255 children [ Shape {{ appearance PBRAppearance {{ baseColor {VIO} roughness 0.5 metalness 0 }} geometry DEF COMPUTER_BOX {Bx(.10,.12,.06)} }} ] }}
    '''
    + shp(0.10, 0, 0.195, Bx(0.40, 0.34, 0.012), '0.75 0.79 0.82')
    + shp(-0.02, 0, 0.53, Bx(0.42, 0.34, 0.27), WHT)
    + shp(-0.02, 0, 0.60, Bx(0.425, 0.345, 0.045), TEAL)
    + shp(0.05, 0, 0.49, Bx(0.17, 0.346, 0.09), AMB)
    + shp(-0.02, 0, 0.672, Bx(0.20, 0.03, 0.02), DARK)
    + shp(0.30, 0, 0.415, Bx(0.07, 0.16, 0.05), DARK)
    + shp(0.338, 0.04, 0.415, 'Cylinder { radius 0.016 height 0.01 }', TEAL, 'rotation 0 1 0 1.5708')
    + shp(0.338, -0.04, 0.415, 'Cylinder { radius 0.016 height 0.01 }', TEAL, 'rotation 0 1 0 1.5708')
    + shp(0.29, 0, 0.10, 'Cylinder { radius 0.045 height 0.06 }', TEAL)
    + '''    Accelerometer { translation 0.30 0 0.4 name "shake" }
    Display { name "board" width 1000 height 170 }
  ]
  name "courier 07"
  controller "courier"
  window "course_panel"
  supervisor TRUE
  boundingObject Pose { translation 0 0 0.25 children [ Box { size 0.66 0.42 0.36 } ] }
  physics DEF BODY Physics { density -1 mass 22 centerOfMass [ 0 0 0.12 ] inertiaMatrix [ 0.6 1.0 1.1 0 0 0 ] }
}
'''
)
open(OUT, 'w').write(s)
print('H', H)
