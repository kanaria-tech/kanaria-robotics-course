import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

A = math.radians(12)
L = 4.0
X0 = 1.2
TOPL = 1.6
h = L * math.sin(A)
X1 = X0 + L * math.cos(A)
W = 1.3


def box(name, x, y, z, sx, sy, sz, col, rot='', mat='floor', bo=True):
    b = f'boundingObject Box {{ size {sx} {sy} {sz} }}\n  contactMaterial "{mat}"' if bo else ''
    return f'''DEF {name} Solid {{
  translation {x:.4f} {y} {z:.4f}
  {rot}
  children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness 0.9 metalness 0 }} geometry Box {{ size {sx} {sy} {sz} }} }} ]
  name "{name.lower()}"
  {b}
}}
'''


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture A4 part 1: motor, gear ratio and heat."
    "A delivery robot has to climb a ramp of 12 degrees."
  ]
  title "A4 part 1 - Climb the ramp"
  basicTimeStep 4
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
  contactProperties [ ContactProperties { material1 "tyre" material2 "floor" coulombFriction [ 1.0 ] bounce 0 softCFM 0.0001 } ]
}
'''
v = vp([2.68, -7.6, 1.75], [2.68, 0, 0.86], 0.86).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
g1 = '0.36 0.42 0.47'
g2 = '0.50 0.56 0.61'
s += box('GROUND', X0 / 2 - 0.9, 0, -0.05, X0 + 1.8, W, 0.1, g1)
cx = X0 + L / 2 * math.cos(A) + 0.05 * math.sin(A)
cz = h / 2 - 0.05 * math.cos(A)
s += box('RAMP', cx, 0, cz, L, W, 0.1, g2, rot=f'rotation 0 -1 0 {A:.6f}')
s += box('TOP', X1 + TOPL / 2, 0, h - 0.05, TOPL, W, 0.1, g1)
s += box('BLOCK', X1 + TOPL / 2 + 0.05, 0, (h - 0.1) / 2, TOPL - 0.1, W - 0.1, h - 0.1, '0.72 0.77 0.81', bo=False)
s += box('GOAL', X1 + 0.55, 0, h + 0.001, 0.05, W, 0.004, '0.18 0.62 0.36', bo=False)
s += box('STOP_BLOCK', -1.75, 0, 0.1, 0.1, W, 0.2, '0.50 0.24 0.17')
wheel = lambda n, x, y, dev: f'''    HingeJoint {{
      jointParameters HingeJointParameters {{ axis 0 1 0 anchor {x} {y} 0 }}
      {dev}
      endPoint DEF {n} Solid {{
        translation {x} {y} 0
        children [
          Pose {{ rotation 1 0 0 1.5708 children [ Shape {{ appearance PBRAppearance {{ baseColor 0.13 0.19 0.24 roughness 0.7 metalness 0 }} geometry Cylinder {{ radius 0.1 height 0.05 subdivision 48 }} }} ] }}
          Pose {{ translation 0 {-.027 if y<0 else .027} 0.055 children [ Shape {{ appearance PBRAppearance {{ baseColor 0.95 0.66 0.23 roughness 0.7 metalness 0 }} geometry Box {{ size 0.03 0.006 0.05 }} }} ] }}
        ]
        name "{n.lower()}"
        contactMaterial "tyre"
        boundingObject Pose {{ rotation 1 0 0 1.5708 children [ Cylinder {{ radius 0.1 height 0.05 subdivision 48 }} ] }}
        physics Physics {{ density -1 mass 1.5 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.004 0.0075 0.004, 0 0 0 ] }}
      }}
    }}
'''
s += '''DEF ROBOT Robot {
  translation 0 0 0.1
  children [
    Pose { translation 0 0 0.10 children [ Shape { appearance PBRAppearance { baseColor 0.04 0.54 0.56 roughness 0.5 metalness 0 } geometry Box { size 0.72 0.40 0.16 } } ] }
    DEF LOAD Pose { translation 0 0 0.29 children [ Shape { appearance DEF LOAD_LOOK PBRAppearance { baseColor 0.75 0.45 0.2 roughness 0.8 metalness 0 } geometry Box { size 0.5 0.34 0.22 } } ] }
'''
s += (
    wheel('LEFT', -0.25, 0.24, 'device [ RotationalMotor { name "left" maxVelocity 1000 maxTorque 500 } PositionSensor { name "left angle" } ]')
    + wheel('RIGHT', -0.25, -0.24, 'device [ RotationalMotor { name "right" maxVelocity 1000 maxTorque 500 } ]')
    + wheel('FRONT_LEFT', 0.25, 0.24, '')
    + wheel('FRONT_RIGHT', 0.25, -0.24, '')
)
s += '''    Display { name "board" width 860 height 230 }
  ]
  name "delivery robot"
  boundingObject Pose { translation 0 0 0.10 children [ Box { size 0.72 0.40 0.16 } ] }
  physics DEF BODY Physics { density -1 mass 34 centerOfMass [ 0 0 0.10 ] inertiaMatrix [ 0.8 1.8 2.0, 0 0 0 ] }
  controller "climb"
  supervisor TRUE
  window "course_panel"
}
'''
open((ROOT + '/webots_exercises/A4_1_climb_the_ramp/worlds/ramp.wbt'), 'w').write(s)
print('h', h, 'X1', X1)
