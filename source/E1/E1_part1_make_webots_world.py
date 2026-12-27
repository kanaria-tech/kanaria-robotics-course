import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import random


def app(c, r=0.8, m=0):
    return f'appearance PBRAppearance {{ baseColor {c} roughness {r} metalness {m} }}'


def solid(n, t, shape, c, r=0.9, bo=True, extra=''):
    return (
        f'Solid {{\n  translation {t}\n  children [ Shape {{ {app(c,r)} geometry {shape} }} {extra} ]\n  name "{n}"\n'
        + (f'  boundingObject {shape}\n' if bo else '')
        + '}\n'
    )


o = ['''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture E1 part 1: many robots without a boss"
    "Ten robots cross a field together. Three of them know the direction."
  ]
  title "E1 part 1 - A flock with a bad radio"
  basicTimeStep 32
  coordinateSystem "ENU"
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  contactProperties [ ContactProperties { material1 "slide" coulombFriction [ 0 ] } ]
}
Viewpoint {
VP
}
Background { skyColor [ 0.72 0.85 0.95 ] luminosity 0.7 }
DirectionalLight { ambientIntensity 0.5 direction 0.4 0.6 -1 intensity 1.7 castShadows FALSE }
''']
o.append(solid('field', '1 0 -0.01', 'Box { size 18.4 7.9 0.02 }', '0.45 0.60 0.28'))
o.append(solid('meadow in the west', '-28.2 0 -0.01', 'Box { size 40 20 0.02 }', '0.45 0.60 0.28'))   # a flock without a guide may leave the field
for i in range(9):
    o.append(solid(f'row {i}', f'1 {-3.4+.85*i:.2f} 0.001', 'Box { size 18.2 0.40 0.004 }', '0.52 0.66 0.33', bo=False))
o.append(solid('line', '6 0 0.003', 'Box { size 0.10 7.4 0.006 }', '0.95 0.66 0.23', bo=False))
for y in (-3.75, 3.75):
    o.append(solid(f'post {y}', f'6 {y} 0.55', 'Cylinder { radius 0.05 height 1.1 }', '0.95 0.66 0.23', bo=False))
for k, y in enumerate((-3.85, 3.85)):
    o.append(solid(f'fence {k}', f'1 {y} 0.22', 'Box { size 18.2 0.04 0.06 }', '0.55 0.40 0.26', bo=False))
    for j in range(10):
        o.append(solid(f'pole {k}{j}', f'{-8+2*j} {y} 0.16', 'Box { size 0.06 0.06 0.32 }', '0.45 0.32 0.2', bo=False))
for k, (x, y, r) in enumerate([(-1.6, 0.35, 0.6), (1.9, -1.1, 0.5), (2.2, 1.7, 0.5)]):
    o.append(
        solid(
            f'bale {k}',
            f'{x} {y} {.35 if r>.55 else .3}',
            f'Cylinder {{ radius {r} height {.7 if r>.55 else .6} }}',
            '0.86 0.69 0.33',
            extra=f'Pose {{ translation 0 0 {.351 if r>.55 else .301} children [ Shape {{ {app("0.93 0.79 0.45")} geometry Cylinder {{ radius {r*.8} height 0.01 }} }} ] }}',
        )
    )
rnd = random.Random(1)  # the judge uses the same rule: START = 1 is this world
wheel = lambda n, y: f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor 0 {y} 0.05 }}
      device [ RotationalMotor {{ name "{n} wheel" maxVelocity 30 maxTorque 2 }} ]
      endPoint Solid {{
        translation 0 {y} 0.05 rotation 1 0 0 1.5708
        children [ Shape {{ {app("0.13 0.17 0.21")} geometry Cylinder {{ radius 0.05 height 0.03 }} }} ]
        name "{n} wheel" boundingObject Cylinder {{ radius 0.05 height 0.03 }}
        physics Physics {{ density -1 mass 0.1 }}
      }}
    }}'''
for i in range(10):
    x = -6.4 + 0.75 * (i // 4) + rnd.uniform(-0.12, 0.12)
    y = -1.1 + 0.75 * (i % 4) + rnd.uniform(-0.12, 0.12)
    a = rnd.uniform(-0.6, 0.6)
    g = i < 3  # the judge gives a flag and the orange colour to the guides, also if GUIDES is changed
    top = 'DEF TOP%d ' % i + app('0.89 0.34 0.18' if g else '0.04 0.54 0.56', 0.45).replace('appearance ', '', 1)
    flag = f'''
    DEF FLAG{i} Pose {{
      translation -0.1 0 {0.3 if g else -1}
      children [
        Shape {{ {app("0.2 0.24 0.28")} geometry Cylinder {{ radius 0.006 height 0.34 }} }}
        Pose {{ translation -0.07 0 0.12 children [ Shape {{ {app("0.95 0.45 0.2")} geometry Box {{ size 0.14 0.008 0.09 }} }} ] }}
      ]
    }}'''
    o.append(f'''DEF R{i} Robot {{
  translation {x:.3f} {y:.3f} 0
  rotation 0 0 1 {a:.3f}
  children [
    Pose {{ translation 0 0 0.075 children [ Shape {{ {app("0.90 0.92 0.94",.5)} geometry Cylinder {{ radius 0.17 height 0.07 }} }} ] }}
    Pose {{ translation 0 0 0.125 children [ Shape {{ appearance {top} geometry Cylinder {{ radius 0.13 height 0.05 }} }} ] }}
    Pose {{ translation 0.12 0 0.125 children [ Shape {{ {app("0.09 0.13 0.17",.3)} geometry Box {{ size 0.07 0.10 0.04 }} }} ] }}{flag}
    Solid {{ translation 0.12 0 0.02 children [ Shape {{ {app("0.3 0.34 0.38")} geometry Sphere {{ radius 0.02 }} }} ] name "ball front" contactMaterial "slide" boundingObject Sphere {{ radius 0.02 }} physics Physics {{ density -1 mass 0.05 }} }}
    Solid {{ translation -0.12 0 0.02 children [ Shape {{ {app("0.3 0.34 0.38")} geometry Sphere {{ radius 0.02 }} }} ] name "ball back" contactMaterial "slide" boundingObject Sphere {{ radius 0.02 }} physics Physics {{ density -1 mass 0.05 }} }}
{wheel("left",.13)}
{wheel("right",-.13)}
    GPS {{ name "gps" }}
    InertialUnit {{ name "compass" }}
    Emitter {{ name "radio out" channel 1 }}
    Receiver {{ name "radio in" channel 1 }}
  ]
  name "robot {i}"
  boundingObject Pose {{ translation 0 0 0.085 children [ Cylinder {{ radius 0.17 height 0.07 }} ] }}
  physics Physics {{ density -1 mass 2 centerOfMass [ 0 0 0.05 ] }}
  controller "flock"
}}
''')
o.append('''Robot {
  children [ Display { name "board" width 448 height 236 } ]
  name "judge"
  controller "judge"
  supervisor TRUE
  window "course_panel"
}
''')
import sys
from webots_viewpoint import vp

V = vp((-0.5, -10.8, 9.6), (-0.5, 0.55, 0), 1.0)
open((ROOT + '/webots_exercises/E1_1_flock_with_bad_radio/worlds/flock_with_bad_radio.wbt'), 'w').write(
    '\n'.join(o).replace('VP\n', '  ' + V.replace(';', '\n  ') + '\n')
)
