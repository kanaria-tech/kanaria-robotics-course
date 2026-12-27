import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
from A3_part1_make_webots_world import box
from math import cos, sin


def shp(x, y, z, geo, col, rot='', ro=0.7, tr=0):
    return f'Pose {{ translation {x} {y} {z} {rot} children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness {ro} metalness 0 transparency {tr} }} geometry {geo} }} ] }}\n'


B = lambda x, y, z: f'Box {{ size {x} {y} {z} }}'
TEAL = '0.04 0.54 0.56'
ORG = '0.89 0.34 0.18'
DARK = '0.13 0.19 0.24'
WOOD = '0.80 0.62 0.40'
s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E3: a guardian between an unreliable driver and the motors."
    "A cart shuttles between A and B. Test dummies step out of three doors."
  ]
  title "E3 - The guardian"
  basicTimeStep 20
  coordinateSystem "ENU"
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
}
'''
v = vp([4.5, -9.2, 6.2], [4.5, 0.40, 0.25], 0.87).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.45 direction 0.35 0.75 -1 intensity 1.6 castShadows TRUE }
'''
s += box('FLOOR', 4.5, 0.3, -0.03, 12.6, 5.4, 0.06, '0.45 0.50 0.54')
DO = (2.4, 4.5, 6.6)
W = 0.5


# far wall (high) and near wall (low, so that we can look in), three doorways each
def wall(y, h, n):
    o = ''
    edges = [-1.6] + [e for d in DO for e in (d - W, d + W)] + [10.6]
    for i in range(0, len(edges), 2):
        a, b = edges[i], edges[i + 1]
        o += box(f'WALL{n}{i//2+1}', round((a + b) / 2, 3), y, h / 2, round(b - a, 3), 0.10, h, '0.93 0.94 0.95')
    return o


s += wall(1.15, 1.5, 'A') + wall(-1.15, 0.28, 'B')
g = ''
for i, d in enumerate(DO):
    for e in (d - W, d + W):
        g += shp(e, 1.09, 0.76, B(0.07, 0.04, 1.52), TEAL if i < 2 else ORG)
        g += shp(e, -1.09, 0.15, B(0.07, 0.04, 0.30), TEAL if i < 2 else ORG)
    g += shp(d, 1.09, 1.52, B(2 * W + 0.07, 0.04, 0.07), TEAL if i < 2 else ORG)
    g += shp(d, 0, 0.002, B(2 * W, 2.2, 0.004), '0.55 0.60 0.64')
    for k in range(i + 1):
        g += shp(d + (k - i / 2) * 0.2, 1.12, 1.62, 'Sphere { radius 0.055 subdivision 3 }', TEAL if i < 2 else ORG)
    g += (
        f'Pose {{ translation {d} 1.08 1.30 rotation 0 0 1 0 children [ Pose {{ translation 0 0.0 0 rotation 1 0 0 1.5708 children [ Shape {{ appearance PBRAppearance {{ baseColor {DARK} roughness 1 metalness 0 }} geometry Mesh {{ url [ ] }} }} ] }} ] }}\n'
        if 0
        else ''
    )
for y in (-0.42, 0.42):
    g += shp(4.5, y, 0.003, B(10.2, 0.03, 0.004), '0.95 0.80 0.35')
for x in (-0.32, 9.32):
    g += shp(x, 0, 0.003, B(0.03, 0.84, 0.004), '0.95 0.80 0.35')
# shelves at A and B
for x in (-1.05, 10.05):
    for z in (0.02, 0.42, 0.82):
        g += shp(x, 0, z, B(0.5, 1.5, 0.03), '0.35 0.40 0.45')
    for a in (-0.24, 0.24):
        for y in (-0.74, 0.74):
            g += shp(x + a, y, 0.45, B(0.03, 0.03, 0.9), '0.35 0.40 0.45')
    for y, z, c in (
        (-0.45, 0.17, WOOD),
        (0.05, 0.17, TEAL),
        (0.5, 0.17, WOOD),
        (-0.3, 0.57, WOOD),
        (0.35, 0.57, '0.36 0.32 0.72'),
        (-0.4, 0.95, TEAL),
        (0.2, 0.95, WOOD),
    ):
        g += shp(x, y, z, B(0.34, 0.36, 0.26), c)
# plants and benches behind the wall
for x in (0.6, 3.45, 5.55, 8.4):
    g += shp(x, 1.75, 0.2, B(1.0, 0.4, 0.4), '0.70 0.74 0.77')
s += g
# dummies
for i, d in enumerate(DO):
    c = '0.93 0.72 0.25'
    s += (
        f'''DEF DUMMY{i+1} Solid {{
  translation {d} 1.45 0
  children [
    '''
        + shp(0, 0, 0.62, 'Cylinder { radius 0.15 height 0.62 }', c)
        + shp(0, 0, 1.06, 'Sphere { radius 0.13 subdivision 3 }', c)
        + shp(0, 0.08, 0.16, 'Cylinder { radius 0.06 height 0.32 }', DARK)
        + shp(0, -0.08, 0.16, 'Cylinder { radius 0.06 height 0.32 }', DARK)
        + shp(0, 0, 0.66, 'Cylinder { radius 0.153 height 0.10 }', DARK)
        + f'''  ]
  name "dummy {i+1}"
  boundingObject Pose {{ translation 0 0 0.6 children [ Cylinder {{ radius 0.18 height 1.2 }} ] }}
}}
'''
    )
eyes = ''
for side, k in (('front', 1), ('back', -1)):
    for j in range(7):
        a = (j - 3) * 0.09
        yaw = a if k > 0 else 3.14159265 + a * (-1)
        # back: beam j points to y = sin(a) as well (only the absolute angle matters)
        eyes += f'''          DistanceSensor {{
            translation {k*.30:.2f} 0 0.02
            rotation 0 0 1 {yaw:.6f}
            name "{side} {j+1}"
            lookupTable [ 0 0 0, 4.2 4.2 0 ]
            type "generic"
          }}
'''
s += (
    '''DEF CART Robot {
  children [
    SliderJoint {
      jointParameters JointParameters { axis 1 0 0 }
      device [
        LinearMotor { name "drive" maxVelocity 5 maxForce 5000 }
        PositionSensor { name "position" }
      ]
      endPoint Solid {
        translation 0 0 0.20
        children [
          '''
    + shp(0, 0, 0, B(0.60, 0.50, 0.18), TEAL, ro=0.5)
    + shp(0, 0, 0.10, B(0.56, 0.46, 0.02), DARK)
    + shp(-0.02, -0.05, 0.24, B(0.36, 0.30, 0.26), WOOD)
    + shp(-0.02, -0.05, 0.24, B(0.365, 0.05, 0.265), '0.93 0.88 0.78')
    + shp(0.285, 0, 0.02, B(0.04, 0.18, 0.06), '0.95 0.66 0.23')
    + shp(-0.285, 0, 0.02, B(0.04, 0.18, 0.06), '0.95 0.66 0.23')
    + ''.join(shp(x, y, -0.11, 'Cylinder { radius 0.09 height 0.05 }', DARK, 'rotation 1 0 0 1.5708') for x in (0.19, -0.19) for y in (0.25, -0.25))
    + eyes
    + '''        ]
        name "cart"
        physics Physics { density -1 mass 20 centerOfMass [ 0 0 0 ] inertiaMatrix [ 1 1 1 0 0 0 ] }
      }
    }
    Display { name "board" width 1000 height 130 }
  ]
  name "guarded cart"
  controller "guardian"
  window "course_panel"
  supervisor TRUE
}
'''
)
open((ROOT + '/webots_exercises/E3_guardian/worlds/guardian.wbt'), 'w').write(s)
