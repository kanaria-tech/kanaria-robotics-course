import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from webots_viewpoint import vp
from A3_part1_make_webots_world import box

s = '''#VRML_SIM R2027a utf8

WorldInfo {
  info [
    "Introduction to Robotics, lecture A3 part 2: stop ten centimetres before the wall."
    "A cart drives towards a wall ten times. Its distance sensor is noisy, late and wrong."
  ]
  title "A3 part 2 - Ten centimetres"
  basicTimeStep 10
  physicsDisableLinearThreshold 0
  physicsDisableAngularThreshold 0
  coordinateSystem "ENU"
}
'''
v = vp([0.70, -2.15, 0.92], [0.70, 0.05, 0.30], 0.80).split(';')
s += 'Viewpoint {\n  ' + '\n  '.join(v) + '\n}\n'
s += '''Background { skyColor [ 0.86 0.9 0.93 ] luminosity 0.6 }
DirectionalLight { ambientIntensity 0.5 direction 0.35 0.6 -1 intensity 1.5 castShadows FALSE }
'''
s += box('FLOOR', 0.6, 0.25, -0.01, 2.6, 1.6, 0.02, '0.36 0.42 0.47')
s += box('WALL', 1.36, 0, 0.17, 0.12, 0.7, 0.34, '0.50 0.24 0.17')
# marks on the floor, measured from the wall (face at x = 1.30)
for i, (d, col, w) in enumerate(
    (
        (0.10, '0.18 0.62 0.36', 0.012),
        (0.05, '0.8 0.83 0.86', 0.004),
        (0.20, '0.8 0.83 0.86', 0.004),
        (0.30, '0.8 0.83 0.86', 0.004),
        (0.40, '0.8 0.83 0.86', 0.004),
        (0.50, '0.8 0.83 0.86', 0.004),
    )
):
    s += f'Pose {{ translation {1.30-d:.3f} 0 0.001 children [ Shape {{ appearance PBRAppearance {{ baseColor {col} roughness 1 metalness 0 }} geometry Box {{ size {w} 0.6 0.002 }} }} ] }}\n'
s += '''DEF CART Robot {
  children [
    SliderJoint {
      jointParameters JointParameters { axis 1 0 0 }
      device [
        LinearMotor { name "drive" maxVelocity 5 maxForce 1000 }
        PositionSensor { name "position" }
      ]
      endPoint Solid {
        translation 0 0 0.09
        children [
          Shape { appearance PBRAppearance { baseColor 0.04 0.54 0.56 roughness 0.5 metalness 0 } geometry Box { size 0.2 0.16 0.09 } }
          Pose { translation -0.02 0 0.065 children [ Shape { appearance DEF BLACK PBRAppearance { baseColor 0.13 0.19 0.24 roughness 0.5 metalness 0 } geometry Box { size 0.13 0.11 0.04 } } ] }
          Pose { translation 0.06 0.085 -0.045 rotation 1 0 0 1.5708 children [ DEF WHEEL Shape { appearance USE BLACK geometry Cylinder { radius 0.04 height 0.025 } } ] }
          Pose { translation -0.06 0.085 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          Pose { translation 0.06 -0.085 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          Pose { translation -0.06 -0.085 -0.045 rotation 1 0 0 1.5708 children [ USE WHEEL ] }
          DistanceSensor {
            translation 0.1 0 0.01
            children [ Pose { translation -0.01 0 0 children [ Shape { appearance PBRAppearance { baseColor 0.95 0.66 0.23 roughness 0.5 metalness 0 } geometry Box { size 0.02 0.06 0.03 } } ] } ]
            name "distance"
            lookupTable [ 0 0 0, 3 3 0 ]
            type "generic"
          }
        ]
        name "cart"
        physics Physics { density -1 mass 2 centerOfMass [ 0 0 0 ] inertiaMatrix [ 0.02 0.02 0.02 0 0 0 ] }
      }
    }
    Display { name "board" width 860 height 220 }
  ]
  name "ten centimetre cart"
  controller "stop"
  supervisor TRUE
  window "course_panel"
}
'''
open((ROOT + '/webots_exercises/A3_2_ten_centimetres/worlds/ten_centimetres.wbt'), 'w').write(s)
