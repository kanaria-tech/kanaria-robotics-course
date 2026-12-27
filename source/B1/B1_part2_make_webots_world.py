import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math
from webots_viewpoint import vp

D = ROOT + '/webots_exercises/B1_2_first_flight/'


def shape(col, geo, tr=0):
    return f'Shape {{ appearance PBRAppearance {{ baseColor {col} roughness 0.8 metalness 0 transparency {tr} }} geometry {geo} }}'


s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture B1 part 2: four loops keep a quadrotor in the air."
    "The drone takes off, visits three of the four corners of a square, and comes back to the middle."
  ]
  title "B1 part 2 - First flight"
  basicTimeStep 4
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}
'''
v = vp([-0.2, -4.7, 2.6], [0, 0, 1.22], 0.76).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.25 0.5 -1 intensity 1.5 castShadows FALSE }
DEF FLOOR Solid {
  translation 0 0 -0.02
  children [ %s ]
  boundingObject Box { size 6 5 0.04 }
}
''' % shape('0.36 0.42 0.47', 'Box { size 6 5 0.04 }')
for i in range(-2, 3):
    s += f"Pose {{ translation {i} 0 0.001 children [ {shape('0.45 0.51 0.56','Box { size 0.01 5 0.002 }')} ] }}\nPose {{ translation 0 {i} 0.001 children [ {shape('0.45 0.51 0.56','Box { size 6 0.01 0.002 }')} ] }}\n"
for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
    s += f"Pose {{ translation {x} {y} 0.5 children [ {shape('0.18 0.62 0.36','Cylinder { radius 0.012 height 1 }')} Pose {{ translation 0 0 0.5 children [ {shape('0.18 0.62 0.36','Sphere { radius 0.05 }',.45)} ] }} ] }}\n"
s += f"Pose {{ translation 0 0 0.003 children [ {shape('0.95 0.66 0.23','Cylinder { radius 0.22 height 0.004 }')} ] }}\n"
A = 0.12


def prop(n, x, y, d):
    return f'''    Propeller {{
      shaftAxis 0 0 1
      centerOfThrust {x} {y} 0.03
      thrustConstants 0 0
      torqueConstants 0 0
      fastHelixThreshold 60
      device RotationalMotor {{ name "{n}" maxVelocity 640 maxTorque 5 }}
      fastHelix Solid {{ translation {x} {y} 0.03 children [ {shape('0.35 0.36 0.80' if d>0 else '0.89 0.34 0.18','Cylinder { radius 0.09 height 0.003 subdivision 36 }',.45)} ] name "{n} fast" }}
      slowHelix Solid {{ translation {x} {y} 0.03 children [ {shape('0.35 0.36 0.80' if d>0 else '0.89 0.34 0.18','Box { size 0.18 0.018 0.004 }')} ] name "{n} slow" }}
    }}
'''


s += '''DEF DRONE Robot {
  translation 0 0 0.05
  children [
    %s
    Pose { translation 0.05 0 0.02 children [ %s ] }
    Pose { rotation 0 0 1 0.7854 children [ %s ] }
    Pose { rotation 0 0 1 -0.7854 children [ %s ] }
%s''' % (
    shape('0.04 0.54 0.56', 'Box { size 0.12 0.08 0.045 }'),
    shape('0.95 0.66 0.23', 'Box { size 0.03 0.05 0.02 }'),
    shape('0.13 0.19 0.24', 'Box { size 0.36 0.018 0.014 }'),
    shape('0.13 0.19 0.24', 'Box { size 0.36 0.018 0.014 }'),
    ''.join(
        prop(n, x * A, y * A, d) for n, x, y, d in (('front left', 1, 1, 1), ('front right', 1, -1, -1), ('rear left', -1, 1, -1), ('rear right', -1, -1, 1))
    ),
)
s += '''    DEF PARCEL Pose { translation 0 0 0 children [ Shape { appearance PBRAppearance { baseColor 0.75 0.45 0.2 roughness 0.9 metalness 0 } geometry DEF PARCEL_BOX Box { size 0.001 0.001 0.001 } } ] }
    GPS { name "gps" }
    InertialUnit { name "attitude" }
    Gyro { name "gyro" }
    Display { name "board" width 860 height 240 }
  ]
  name "drone"
  boundingObject Box { size 0.3 0.3 0.05 }
  physics DEF MASS Physics { density -1 mass 0.5 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.0035 0.0035 0.006 0 0 0 ] }
  controller "fly"
  window "course_panel"
  supervisor TRUE
}
'''
open(D + 'worlds/first_flight.wbt', 'w', encoding='utf-8').write(s)
